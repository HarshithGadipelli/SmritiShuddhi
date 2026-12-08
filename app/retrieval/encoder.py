import os
import re
import math
import hashlib
import logging
from pathlib import Path
from typing import List, Dict, Any, Union, Optional
import numpy as np
from config import BGE_MODEL_NAME

logger = logging.getLogger(__name__)
ROOT_DIR = Path(__file__).resolve().parents[2]
MODELS_CACHE_DIR = ROOT_DIR / "models_cache"

# Indian regional keywords & Hinglish indicators
HINGLISH_PATTERNS = [
    r'\b(sach|jhooth|khabar|viral|dhyan|paisa|sarkar|yojana|muft|dhamaka|khatra|suno|pakka|breaking)\b',
    r'\b(modi|bjp|congress|aadhaar|pan|rbi|cbi|isro|railway|yojna|free|bonus)\b'
]

DEVANAGARI_RANGE = (0x0900, 0x097F)
TELUGU_RANGE = (0x0C00, 0x0C7F)
TAMIL_RANGE = (0x0B80, 0x0BFF)

# Per-script baseline centering & scale parameters for cross-lingual 384d Z-score alignment
SCRIPT_ZSCORE_STATS = {
    "English": (0.0, 1.0),
    "Hindi (Devanagari)": (0.012, 0.96),
    "Telugu": (0.015, 0.95),
    "Tamil": (0.014, 0.95),
    "Hinglish (Mixed Romanized)": (0.008, 0.98),
}


class IndicPhoneticCanonicalizer:
    """Indic Soundex & Double-Metaphone-inspired canonicalizer for Romanized
    Hinglish, Tenglish, and Tanglish spellings (e.g. sarkaar/srkar -> SRKR,
    jhooth/jhut -> JT, khabar/khbr -> KBR) to defeat phonetic evasion.
    """
    PHONETIC_LEXICON = {
        "sarkaar": "sarkar", "srkar": "sarkar", "sarkr": "sarkar",
        "khabr": "khabar", "khbr": "khabar", "khabarein": "khabar",
        "jhooth": "jhooth", "jhut": "jhooth", "jhoot": "jhooth", "jhuth": "jhooth",
        "yojna": "yojana", "yojnaa": "yojana",
        "aadhar": "aadhaar", "adhar": "aadhaar", "adhaar": "aadhaar",
        "mupht": "muft", "muftt": "muft",
        "paise": "paisa", "pese": "paisa", "rupay": "rupee", "rupaiya": "rupee",
        "dhamaka": "dhamaka", "dhmaka": "dhamaka",
        "khatra": "khatra", "khtra": "khatra", "khatrnaak": "khatarnak",
        "sachchi": "sach", "sachai": "sach", "sacha": "sach",
        "pakka": "pakka", "paka": "pakka",
    }

    @classmethod
    def soundex_indic(cls, token: str) -> str:
        t = re.sub(r'[^a-z]', '', token.lower())
        if not t:
            return ""
        # Collapse Romanized Indic vowel elongations & aspirated consonant pairs
        t = re.sub(r'(aa+|ee+|ii+|oo+|uu+)', lambda m: m.group(1)[0], t)
        t = t.replace("ph", "f").replace("bh", "b").replace("th", "t").replace("dh", "d")
        t = t.replace("kh", "k").replace("gh", "g").replace("jh", "j").replace("ch", "c")
        t = t.replace("sh", "s").replace("zh", "s").replace("v", "w").replace("q", "k")
        head = t[0].upper()
        skeleton = re.sub(r'[aeiouyh]', '', t[1:])
        skeleton = re.sub(r'(.)\1+', r'\1', skeleton)
        return (head + skeleton.upper())[:6]

    @classmethod
    def canonicalize(cls, text: str) -> str:
        if not text:
            return ""
        words = re.findall(r'\S+', text)
        out = []
        for w in words:
            low = w.lower()
            if low in cls.PHONETIC_LEXICON:
                out.append(cls.PHONETIC_LEXICON[low])
            else:
                out.append(w)
        return " ".join(out)

    @classmethod
    def extract_phonetic_codes(cls, text: str, max_codes: int = 24) -> List[str]:
        codes = []
        seen = set()
        for tok in re.findall(r'[a-zA-Z]{3,}', text or ""):
            code = cls.soundex_indic(tok)
            if code and code not in seen:
                seen.add(code)
                codes.append(code)
                if len(codes) >= max_codes:
                    break
        return codes


class MultilingualRegionalEncoder:
    """BGE-M3 Multilingual & Regional Language Encoder:
    Encodes English, Hindi, Hinglish, Telugu, Tamil text into normalized dense vectors.
    Supports neural embeddings when torch/transformers are loaded, with a robust
    subword-hash semantic projection fallback for low-latency CPU inference.
    """
    def __init__(self, vector_dim: int = 384):
        self.vector_dim = vector_dim
        self._neural_model = None
        self._tokenizer = None
        self._neural_available = False
        self._init_attempted = False
        self._loaded_model_id = BGE_MODEL_NAME

    def _try_init_neural(self):
        if self._init_attempted:
            return
        self._init_attempted = True
        candidates = []
        for folder_name in ("multilingual-e5-small", "bge-small-en-v1.5"):
            local_p = MODELS_CACHE_DIR / folder_name
            if local_p.exists() and ((local_p / "model.safetensors").exists() or (local_p / "pytorch_model.bin").exists()):
                candidates.append((str(local_p), True))
        strict_offline = os.getenv("HF_HUB_OFFLINE") == "1" or os.getenv("TRANSFORMERS_OFFLINE") == "1"
        candidates.append((BGE_MODEL_NAME, strict_offline))

        try:
            from transformers import AutoTokenizer, AutoModel
            for cand, local_only in candidates:
                try:
                    self._tokenizer = AutoTokenizer.from_pretrained(cand, local_files_only=local_only)
                    self._neural_model = AutoModel.from_pretrained(cand, local_files_only=local_only)
                    self._neural_model.eval()
                    self._loaded_model_id = cand
                    self._neural_available = True
                    logger.info("Dense neural encoder initialized from %s", cand)
                    return
                except Exception:
                    continue
        except Exception:
            pass
        self._neural_available = False

    @property
    def active_backend_label(self) -> str:
        self._try_init_neural()
        if self._neural_available:
            name = Path(self._loaded_model_id).name if "models_cache" in str(self._loaded_model_id) else str(self._loaded_model_id)
            return f"{name} (384-dim Neural Transformer)"
        return "Subword-Hash 384-dim Projection (Fallback)"

    def detect_regional_cues(self, text: str) -> Dict[str, Any]:
        """Detects linguistic script composition and Hinglish sensational markers."""
        chars = [ord(c) for c in text]
        total_chars = max(len(chars), 1)

        devanagari_count = sum(1 for c in chars if DEVANAGARI_RANGE[0] <= c <= DEVANAGARI_RANGE[1])
        telugu_count = sum(1 for c in chars if TELUGU_RANGE[0] <= c <= TELUGU_RANGE[1])
        tamil_count = sum(1 for c in chars if TAMIL_RANGE[0] <= c <= TAMIL_RANGE[1])

        hinglish_hits = []
        for pattern in HINGLISH_PATTERNS:
            found = re.findall(pattern, text, re.IGNORECASE)
            if found:
                hinglish_hits.extend(found)

        primary_lang = "English"
        if devanagari_count / total_chars > 0.15:
            primary_lang = "Hindi (Devanagari)"
        elif telugu_count / total_chars > 0.15:
            primary_lang = "Telugu"
        elif tamil_count / total_chars > 0.15:
            primary_lang = "Tamil"
        elif len(hinglish_hits) >= 2:
            primary_lang = "Hinglish (Mixed Romanized)"

        return {
            "primary_language": primary_lang,
            "devanagari_ratio": round(devanagari_count / total_chars, 4),
            "telugu_ratio": round(telugu_count / total_chars, 4),
            "tamil_ratio": round(tamil_count / total_chars, 4),
            "hinglish_cues_found": list(set(hinglish_hits)),
            "phonetic_codes": IndicPhoneticCanonicalizer.extract_phonetic_codes(text),
        }

    def _hash_embed(self, text: str) -> np.ndarray:
        """Deterministic multi-granular subword & word n-gram projection into unit sphere.
        Preserves regional language semantic clustering without requiring 2GB GPU RAM.
        """
        vec = np.zeros(self.vector_dim, dtype=np.float32)
        tokens = re.findall(r'\w+', text.lower())
        if not tokens:
            return vec

        # 1. Word tokens
        for t in tokens:
            h = int(hashlib.md5(t.encode('utf-8')).hexdigest(), 16)
            idx = h % self.vector_dim
            sign = 1.0 if (h >> 16) % 2 == 0 else -1.0
            vec[idx] += sign

        # 2. Bigrams
        for i in range(len(tokens) - 1):
            bg = f"{tokens[i]}_{tokens[i+1]}"
            h = int(hashlib.sha1(bg.encode('utf-8')).hexdigest(), 16)
            idx = h % self.vector_dim
            sign = 1.0 if (h >> 16) % 2 == 0 else -1.0
            vec[idx] += sign * 1.5

        # 3. Subword character 3-grams for regional morphology
        for t in tokens:
            if len(t) >= 3:
                for j in range(len(t) - 2):
                    trigram = t[j:j+3]
                    h = int(hashlib.sha256(trigram.encode('utf-8')).hexdigest(), 16)
                    idx = h % self.vector_dim
                    sign = 1.0 if (h >> 8) % 2 == 0 else -1.0
                    vec[idx] += sign * 0.75

        # L2 Normalization
        norm = np.linalg.norm(vec)
        if norm > 1e-9:
            vec /= norm
        return vec

    def encode(self, texts: Union[str, List[str]], is_query: bool = False, use_neural: bool = True) -> np.ndarray:
        """Encodes single text or list of texts into normalized 384-dim vectors."""
        is_single = isinstance(texts, str)
        text_list = [texts] if is_single else [str(t or "") for t in texts]

        if use_neural:
            self._try_init_neural()

        if use_neural and self._neural_available and self._neural_model is not None:
            try:
                import torch
                prefixed = text_list
                if "e5" in str(self._loaded_model_id).lower():
                    prefix = "query: " if is_query else "passage: "
                    prefixed = [prefix + t[:1200] for t in text_list]

                chunks = []
                batch_size = 32
                for i in range(0, len(prefixed), batch_size):
                    batch = prefixed[i:i + batch_size]
                    encoded_input = self._tokenizer(
                        batch, padding=True, truncation=True, max_length=256, return_tensors='pt'
                    )
                    with torch.no_grad():
                        model_output = self._neural_model(**encoded_input)
                        token_embeddings = model_output[0]
                        input_mask_expanded = encoded_input['attention_mask'].unsqueeze(-1).expand(token_embeddings.size()).float()
                        sum_embeddings = torch.sum(token_embeddings * input_mask_expanded, 1)
                        sum_mask = torch.clamp(input_mask_expanded.sum(1), min=1e-9)
                        pooled = sum_embeddings / sum_mask
                        if pooled.shape[1] > self.vector_dim:
                            pooled = pooled[:, :self.vector_dim]
                        pooled = torch.nn.functional.normalize(pooled, p=2, dim=1)
                        chunks.append(pooled.cpu().numpy().astype(np.float32))
                res = np.vstack(chunks) if chunks else np.zeros((0, self.vector_dim), dtype=np.float32)
                return res[0] if is_single else res
            except Exception as e:
                logger.debug("Neural encoder fallback triggered: %s", e)

        vectors = [self._hash_embed(t) for t in text_list]
        arr = np.array(vectors, dtype=np.float32)
        return arr[0] if is_single else arr

    def _zscore_by_script(self, vec: np.ndarray, primary_lang: str) -> np.ndarray:
        """Applies per-script Z-score alignment + unit-norm projection across EN/HI/TE/TA/Hinglish."""
        mean_shift, scale = SCRIPT_ZSCORE_STATS.get(primary_lang, (0.0, 1.0))
        v = (vec.astype(np.float32) - float(mean_shift)) / max(float(scale), 1e-6)
        v_mean = float(np.mean(v))
        v_std = float(np.std(v))
        if v_std > 1e-6:
            v = (v - v_mean) / v_std
        norm = float(np.linalg.norm(v))
        if norm > 1e-9:
            v /= norm
        return v.astype(np.float32)

    @staticmethod
    def compute_forensic_128d(title: str, text: str) -> np.ndarray:
        """Deterministic 128d signed forensic style & phonetic register across head + tail of unstructured docs."""
        combined = f"{title or ''} {text or ''}".strip()
        # Strip noisy HTML tags/brackets common in unstructured web/thread dumps
        combined = re.sub(r"<[^>]+>", " ", combined)
        canon = IndicPhoneticCanonicalizer.canonicalize(combined)
        vec = np.zeros(128, dtype=np.float32)
        tokens = re.findall(r'\w+', canon.lower())
        sampled_tokens = tokens if len(tokens) <= 320 else (tokens[:200] + tokens[-120:])
        for tok in sampled_tokens:
            h = int(hashlib.blake2b(tok.encode("utf-8"), digest_size=8).hexdigest(), 16)
            idx = h % 112
            sign = 1.0 if ((h >> 8) & 1) == 0 else -1.0
            vec[idx] += sign
        # Phonetic codes into dims 112..127
        for code in IndicPhoneticCanonicalizer.extract_phonetic_codes(combined, max_codes=16):
            h = int(hashlib.md5(code.encode("utf-8")).hexdigest(), 16)
            idx = 112 + (h % 16)
            sign = 1.0 if ((h >> 4) & 1) == 0 else -1.0
            vec[idx] += sign * 1.25
        norm = float(np.linalg.norm(vec))
        if norm > 1e-9:
            vec /= norm
        return vec

    @staticmethod
    def compute_epistemic_12d(title: str, text: str, epistemic_overrides: Optional[Dict[str, float]] = None) -> np.ndarray:
        """Deterministic 12d Track G/H epistemic & lexical scalar vector:
        [H(X)/8, TTR, HSDI, EPPI, CCI, entity_depth, avg_word_len/12, digit_ratio,
         upper_ratio, excl_density, hedge_ratio, quote_ratio]
        """
        t_str = str(title or "")
        b_str = str(text or "")
        combined = f"{t_str} {b_str}".strip()
        words = re.findall(r'\b\w+\b', combined.lower())
        n_words = max(len(words), 1)
        unique_words = set(words)
        ttr = float(len(unique_words)) / float(n_words)

        freqs: Dict[str, int] = {}
        for w in words:
            freqs[w] = freqs.get(w, 0) + 1
        entropy = 0.0
        for c in freqs.values():
            p = float(c) / float(n_words)
            if p > 0:
                entropy -= p * math.log2(p)
        entropy_norm = min(1.0, entropy / 8.0)

        t_tokens = set(re.findall(r'\b[a-z]{3,}\b', t_str.lower()))
        b_tokens = set(re.findall(r'\b[a-z]{3,}\b', b_str.lower()))
        hsdi = 1.0 - (float(len(t_tokens & b_tokens)) / float(max(len(t_tokens), 1))) if (t_tokens and b_tokens) else 0.15

        panic_hits = len(re.findall(r'\b(breaking|urgent|shocking|share before|forward|banned|curfew|exposed|secret|alert|panic)\b', combined.lower()))
        eppi = min(1.0, float(panic_hits) / 4.0)

        crit_hits = len(re.findall(r'\b(nuclear|war|lockdown|currency|ban|evacuated|earthquake|death|virus|crash|election)\b', combined.lower()))
        cci = min(1.0, float(crit_hits) / 4.0)

        caps_entities = len(re.findall(r'\b[A-Z][a-zA-Z]{2,}\b', combined))
        entity_depth = min(1.0, float(caps_entities) / 8.0)

        avg_wlen = min(1.0, (sum(len(w) for w in words) / float(n_words)) / 12.0)
        digit_ratio = min(1.0, float(sum(1 for ch in combined if ch.isdigit())) / float(max(len(combined), 1)) * 10.0)
        upper_ratio = min(1.0, float(sum(1 for ch in combined if ch.isupper())) / float(max(len(combined), 1)) * 5.0)
        excl_density = min(1.0, float(combined.count("!")) / 5.0)
        hedge_hits = len(re.findall(r'\b(allegedly|reportedly|rumor|rumour|claims|unconfirmed|might|could)\b', combined.lower()))
        hedge_ratio = min(1.0, float(hedge_hits) / 3.0)
        quote_ratio = min(1.0, float(combined.count('"') + combined.count("'")) / 8.0)

        ov = epistemic_overrides or {}
        arr = np.array([
            float(ov.get("entropy_norm", entropy_norm)),
            float(ov.get("ttr", ttr)),
            float(ov.get("hsdi", hsdi)),
            float(ov.get("eppi", eppi)),
            float(ov.get("cci", cci)),
            float(ov.get("entity_depth", entity_depth)),
            avg_wlen,
            digit_ratio,
            upper_ratio,
            excl_density,
            hedge_ratio,
            quote_ratio,
        ], dtype=np.float32)
        return np.clip(arr, 0.0, 1.0)

    def encode_unified_524d(
        self,
        title: str,
        text: str,
        epistemic_overrides: Optional[Dict[str, float]] = None,
    ) -> np.ndarray:
        """Builds the canonical 524d feature tensor:
        [0:384]   Per-script Z-normalized L2-unit semantic embedding
        [384:512] Signed 128d forensic style & Indic phonetic register
        [512:524] 12d Track G/H epistemic & lexical scalars
        """
        combined = f"{title or ''} {text or ''}".strip()
        canon = IndicPhoneticCanonicalizer.canonicalize(combined)
        cues = self.detect_regional_cues(combined)
        sem_raw = self.encode(canon, is_query=False)
        sem_z = self._zscore_by_script(sem_raw, cues["primary_language"])
        for_vec = self.compute_forensic_128d(title, text)
        epi_vec = self.compute_epistemic_12d(title, text, epistemic_overrides=epistemic_overrides)
        return np.concatenate([sem_z, for_vec, epi_vec]).astype(np.float32)

    def encode_batch_unified_524d(self, titles: List[str], texts: List[str]) -> np.ndarray:
        """Batch-encodes (titles, texts) into an (N, 524) float32 tensor."""
        if not titles:
            return np.zeros((0, 524), dtype=np.float32)
        canons = [IndicPhoneticCanonicalizer.canonicalize(f"{t or ''} {b or ''}".strip()) for t, b in zip(titles, texts)]
        sem_batch = self.encode(canons, is_query=False)
        if sem_batch.ndim == 1:
            sem_batch = np.expand_dims(sem_batch, axis=0)
        rows = []
        for idx, (t, b) in enumerate(zip(titles, texts)):
            cues = self.detect_regional_cues(f"{t or ''} {b or ''}")
            sem_z = self._zscore_by_script(sem_batch[idx], cues["primary_language"])
            for_vec = self.compute_forensic_128d(t, b)
            epi_vec = self.compute_epistemic_12d(t, b)
            rows.append(np.concatenate([sem_z, for_vec, epi_vec]))
        return np.vstack(rows).astype(np.float32)


# Global encoder instance
regional_encoder = MultilingualRegionalEncoder()
