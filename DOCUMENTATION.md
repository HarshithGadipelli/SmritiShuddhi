# Smriti Shuddhi (स्मृति शुद्धि) — Complete System, Algorithmic, Security & API Documentation

> **Smriti Shuddhi** (*"Purification of Memory"*) is a production-deployed, multilingual (**EN / HI / TE / TA / Hinglish-Tenglish-Tanglish**), multimodal fake news verification and cryptographically verifiable exact machine unlearning platform.
>
> It combines a **21-Track Concurrent Neuro-Symbolic & Multimodal Verification Pipeline (Tracks A–U + Bayesian MoE Fusion)** with a **6-Strategy Non-Duplicate Exact Machine Unlearning Suite (`524d` Cholesky / Block-Woodbury, `140d` DaRE-RF, `S3T` $K=5 \times S=10$ SISA, `SIFT-LoRA`, `Unified Master Hybrid`, and `Gold Baseline`)**, **8-Store Feature- & Propagation-Level Zero-Trace Purge**, **Strict Sibling Preservation**, **Automated 24h TTL + 3-Day Retroactive Audits**, **`smritishuddhiAI` Operations Copilot**, and **Lean Free-Tier Cloud Architecture**.

- **Frontend (Cloudflare Pages Primary & Worker Proxy):** `https://smritishuddhi.pages.dev` (`smritishuddhi.smritishuddhi.workers.dev`)
- **Backend API (Google Cloud Run `asia-south1`):** `https://smritishuddhi-889339834867.asia-south1.run.app`
- **Repository:** `https://github.com/HarshithGadipelli/SmritiShuddhi.git`
- **Complement Guide:** See also [SMRITI_SHUDDHI_COMPLETE_GUIDE.md](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/docs/SMRITI_SHUDDHI_COMPLETE_GUIDE.md) for a plain-English + operational handbook.
- **Exhaustive Technical Encyclopedia (TXT):** See [SMRITI_SHUDDHI_TECHNICAL_ENCYCLOPEDIA.txt](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/docs/SMRITI_SHUDDHI_TECHNICAL_ENCYCLOPEDIA.txt) for complete mathematical specifications of all 21 tracks, all 6 unlearning algorithms, 4-pillar empirical proofs, and 45 verified IEEE/ACM/ML research citations.
- **Role Accounts:**
  - **Admin (Chief Fact-Checking Editor):** `Krishna` (`admin@veritas.org` / `admin123`)
  - **Journalist / Reporter:** `Sanjay` (`reporter@times.com` / `user123`)
  - **Citizen:** `Priya Sharma` (`citizen@wire.in` / `user123`)

---

## 1. Objectives & Role-Separated Platform Architecture

### Primary Project Objectives
1. **Accurate, Explainable Verification Across Any Medium or Language:** Detect fabricated hoaxes, manipulated half-truths, recycled archive hijacks, visual splices, audio/video claims, and unstructured document leaks across global & Indian languages while avoiding false bans on developing stories or conditional future forecasts (`FUTURE_WATCH`).
2. **True Mathematical Machine Unlearning (Zero Residual Influence):** Remove any retracted, poisoned, fake, or stale article's mathematical influence from **every mutable model, feature store, shard CSV, vector DB, graph node, cache, visual `pHash`, and propagation log** down to machine precision (`||w_u - w_gold||_2 < 10^-14`)—without disturbing sibling articles (`zero_collateral_deletions`).
3. **Proactive Self-Healing Editorial Safety:** Never rely solely on user removal requests; proactively re-scan already-published dispatches every 3 days (plus on-demand Admin **🔍 Re-Audit Published**) and auto-expire unheld fake claims after 24 hours.
4. **Defense-in-Depth Security & Free-Tier Resilience:** Prevent SSRF, DoS bursts, XSS/clickjacking, Byzantine anchor deletions, and Supabase 5 GB egress spikes via lean SQL projections, in-memory write-invalidated caches, and automatic SQLite WAL failover.

### End-to-End Architecture

```mermaid
flowchart TB
    Browser["Reporter / Citizen / Admin Broadsheet UI (Paper, Light, Dark)"] -->|"HTTPS + WSS"| CF["Cloudflare Pages & Edge Worker\nStatic Assets (max-age=3600) + Proxy /api/*, /ws"]
    CF -->|"HTTPS REST + Rate Limit + Security Headers"| CR["Google Cloud Run (asia-south1)\nFastAPI + Uvicorn (1 vCPU, 2 GiB RAM, Scale-to-Zero)"]

    subgraph Part1["Part 1: Multimodal 21-Track Verification & Feature Geometry (Tracks A-U)"]
        Ingest["Input Collector: Text / SSRF-Guarded URL / Multimodal File\n(Image ELA, pHash, EXIF OCR + Audio/Video + PDF/DOCX/JSON/HTML/CSV/EML)"]
        Norm["Track M Adversarial Sanitizer + Track S IndicPhoneticCanonicalizer\nUnified 524d Tensor = 384d Per-Script Z-Semantic + 128d Head+Tail Forensic + 12d Epistemic"]
        Heads["Track A Frozen DeBERTa-v3-xsmall + K=5 Rank-8 LoRA\nTrack A2 Cholesky-524d | Track A3 DaRE-RF 140d | Track B BGE + Qdrant HNSW"]
        TracksCU["Tracks C-U: NetworkX KG, Quant KB (Lakh/Crore + Future Watch), Sub-Claim J,\nZero-Knowledge K, Multimodal L, Open-Meteo O, Google FactCheck P, RSS Wires Q, Diffusion R, Gemini U"]
        Fusion["5-Pillar Bayesian MoE Fusion (0.30 / 0.70 Thresholds) + Schema.org ClaimReview JSON-LD"]
    end

    subgraph Routing["Verification & Enrollment Routing"]
        Pub["PUBLISHED (P_fake < 0.30) -> Reporter Front Page + Online ML Enrollment"]
        Future["FUTURE_WATCH / HALF_TRUTH -> Pending DB Watchlist (skip_ml_enrollment=True, 0 Weight Contamination)"]
        Block["BLOCKED_HIGH_RISK_FAKE -> Quarantine Queue + 24h Auto-Unlearn Countdown + pHash Registry"]
    end

    subgraph Part2["Part 2: 6-Strategy Exact Unlearning, Sibling Isolation & 8-Store Purge"]
        LiveMode["Live Mode: Unified Master Hybrid (algorithm_4_hybrid) / Bulk Select / 24h Auto-TTL Sweep / Byzantine Guard"]
        DemoMode["Research Demo Mode: Isolated 6-Clone DeepCopy Sandbox (Zero Live DB Mutation)"]
        Purge8["Strict Target-ID Isolation + 8-Store Purge (DB News, Training, SISA CSVs, Cholesky/SVM,\nQdrant/pgvector, Cache/KG, 524d/140d/pHash Features, Propagation/Device Traces) + Merkle Root"]
    end

    CR --> Ingest --> Norm --> Heads --> Fusion
    Norm --> TracksCU --> Fusion
    Fusion --> Pub
    Fusion --> Future
    Fusion --> Block
    Pub --> LiveMode
    Block --> LiveMode
    LiveMode --> Purge8
    Pub --> DemoMode
```

### Role-Based Interface Boundaries ([enterprise_dashboard.html](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/templates/enterprise_dashboard.html), [dashboard.js](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/static/dashboard.js))
- **Citizen / Journalist (`USER` / `REPORTER`):** Views the **Reporter Front Page Edition Desk** (`#reporterFrontPageCard`), reads full broadsheet dispatches & XAI certificates (`#articleModal` with solid opaque `var(--bg-card)` panels), uses blank placeholder-guided **Submit News & Scan** (text, URL, or multimodal file + optional Quick Test Scenarios), listens via AI Anchor TTS, flags outdated articles, and monitors **My Submissions**.
- **Admin (`ADMIN`):** Unlocks `.admin-only-ui` / `.admin-only-tab` controls: **Knowledge Graph** modal, **Sync Live Wire**, **API Settings**, **Admin Live Wire Stream** tab, **Admin Research Lab & Unlearning Workbench** (single/bulk multi-select unlearning, `Hold 24h` TTL override, **🧹 Prune Stale Wire**, **🔍 Re-Audit Published**), Live Process Pipeline (`#liveChosenProcessCard`), **Unified 6-Clone Research Demo Mode** (`#btnSpawnAndCompareAll7` + `#researchDemoProcessGrid`), Interactive Memory Probe, 4-Pillar Evaluation Scorecard, Merkle Ledger, and **`smritishuddhiAI` Copilot**.

---

## 2. Models Trained vs. Frozen & Complete 21-Track Pipeline

### Main Detection & Unlearning Models Used (And Why Each Exists)

| Layer | Component / Class | File | Mutable on News? | Role in Detection & Unlearning |
| :--- | :--- | :--- | :--- | :--- |
| **Base Semantic Transformer** | `FrozenDebertaBackbone` (`microsoft/deberta-v3-xsmall`) | [lora_sisa.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/lora_sisa.py) | **Frozen (`requires_grad=False`)** | Produces invariant linguistic contextual embeddings (`s_style` backbone); never memorizes citizen news. |
| **Multilingual & Dialect Projector** | `MultilingualRegionalEncoder` (`BAAI/bge` + `IndicPhoneticCanonicalizer`) | [encoder.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/encoder.py) | **Frozen** | Maps EN, HI, TE, TA & Hinglish/Tenglish/Tanglish + head/tail 320-token unstructured docs to unified **`524d` (`384d + 128d + 12d`)**. |
| **Rank-8 Modular LoRA Adapters** | `LoRADrivenSemanticSISAEngine` ($K=5$ PyTorch shard adapters) | [lora_sisa.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/lora_sisa.py) | **Yes (per shard)** | Sharded adapter weights (`adapter_model.pt`) retrained only for the affected shard on unlearn. |
| **Exact Algebraic Solver (`524d`)** | `CholeskyExactStreamEngine` (`R`, `C`, `weights`, Platt `(a, b)`) | [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) | **Yes** | Rank-1 `cholupdate(R, x, '+/-')` & Block-Woodbury `P_u`; refits Platt calibration strictly on $D \setminus D_f$ on unlearn ($L_2 < 10^{-14}$). |
| **Exact Forensic Forest (`140d`)** | `DaRERandomForestEngine` (`X_140`, `y_bin`, leaf histograms) | [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) | **Yes** | Non-linear tree ensemble on `128d` forensic + `12d` epistemic scalars; prunes only branches traversed by deleted samples. |
| **Closed-Form SVM (`320d`)** | `DecrementalClosedFormSVMEngine` ($H^{-1}$, `weights`) | [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) | **Yes** | Legacy frozen static TF-IDF linear comparator with Sherman-Morrison $H^{-1}$ updates. |
| **Partitioned Linear SISA** | `SISADataPartitioningEngine` ($K=5 \times S=10$) & `ModularLoRADeactivationEngine` | [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) | **Yes** | S3T micro-slice partition isolation (`98%` slice preservation) & domain `SIFT-Mask` slice zeroing. |
| **Gold Reference** | `BaselineFullRetrainEngine` | [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) | **Yes** | Clean-room full refit on $D \setminus D_f$ serving as $L_2 = 0.0$ ground truth. |
| **Vector / Graph / Media / Prop** | `QdrantVectorStore`, `ChronologicalGraphEngine`, `MultimodalForensicsEngine`, `WebsitePropagationTracker`, `Cache` | [vector_store.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/vector_store.py), [graph_store.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/graph_store.py) | **Yes** | Stores evidence vectors, SPO edges, visual `pHash` registry, SHA-256 verdict caches, and anonymized share/device diffusion records—all purged per target ID on unlearn. |

### Full 21-Track Inference Registry (`execute_hybrid_inference` in [main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py))

| Track | Engine / Source | Function & Forensic Signal |
| :--- | :--- | :--- |
| **Track A** | Frozen `deberta-v3-xsmall` + $K=5$ Rank-8 LoRA + `Track A2/A3` (`Cholesky-524d` & `DaRE-RF 140d`) | Stylistic sensationalism & manipulation intent (`s_style`). |
| **Track B** | `MultilingualRegionalEncoder` (`384d` BGE) + Qdrant HNSW + optional `pgvector` | Cosine retrieval vs. verified corpus & debunk archive (`s_fact`). |
| **Track C** | `ChronologicalGraphEngine` (NetworkX + optional Neo4j) | Entity timeline consistency, canonical event hashing (`RECYCLED_ARCHIVE_HIJACK`), & continuous `PUBLISHED` graph enrollment (`add_article_event_edges`). |
| **Track D** | `QuantitativeAnomalyEngine` ([knowledge_base.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/knowledge_base.py)) | Sensex, RBI INR, MCX Gold (`lakh`/`crore`/`k` multiplier normalization + `FUTURE_COMMODITY_PROJECTION` deferral), Brent crude, global temperatures, box-office, sports bounds (`s_quant`). |
| **Track E** | `PropagationAnalyzer` ([knowledge_base.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/knowledge_base.py)) | Forward triggers (`forward before deleted`), anonymous chain framing, source accreditation (`s_propagation`, `s_source`). |
| **Track F** | `InternalEvidenceEngine` | Offline verified sovereign & institutional campaign debunk matching. |
| **Track G** | `EntitySpecificityAnalyzer` | Entity attribution depth vs. vague anonymous clickbait penalty. |
| **Track H** | `JustificationMetricsEngine` & `HeadlineStanceAnalyzer` | `HSDI` headline-body divergence, Shannon Entropy $H(X)$, `TTR`, Panic Index `EPPI`, Criticality `CCI`. |
| **Track I** | `BreakingNewsCorroborationEngine` (`CSCI`) | Cross-wire breaking corroboration with token-Jaccard (`>0.82`) Syndication De-Duplication collapsing copy-paste non-Tier-1 clusters into `Effective_Sources = 1.0`. |
| **Track J** | `SubclaimDecompositionEngine` | Clause-level decomposition isolating **Half-Truths (`PARTIALLY_TRUE_MISLEADING`)**. |
| **Track K** | `ZeroKnowledgeDisambiguator` | Separates authentic scoops, impossible claims, and `STAGE_FUTURE_FORECAST_WATCH`. |
| **Track L** | `MultimodalForensicsEngine` ([knowledge_base.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/knowledge_base.py)) & [document_parser.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/utils/document_parser.py) | Image **ELA splice analysis**, **64-bit `pHash` recycled-image registry**, **EXIF software tamper detection**, image-headline congruence (`IHTC`), audio/video transcription, & W3C Schema.org `ClaimReview` JSON-LD. |
| **Track M** | `AdversarialDefense` ([external_verifiers.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/external_verifiers.py)) | Zero-width characters, Unicode homoglyphs, leetspeak obfuscation, Indic phonetic variant normalization (`IndicPhoneticCanonicalizer`), & prompt injection stripping. |
| **Track N** | `StructuredNER` | Named entity & SPO triple extraction, quote lineage, optional Wikidata plausibility checks. |
| **Track O** | `LiveWeatherVerifier` (**Open-Meteo API**, zero-key) | Real-time global meteorological temperature/rain corroboration. |
| **Track P** | `LiveFactCheckClient` (**Google Fact Check API** + IFCN/PIB RSS fallback) | Known debunk registry cross-checking. |
| **Track Q** | `LiveCorroborationClient` (RSS wires + **Guardian / GNews / TheNewsAPI**) | Live multi-publisher corroboration & market checks. |
| **Track R** | `WebsitePropagationTracker` ([external_verifiers.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/external_verifiers.py)) | Diffusion velocity $\mathrm{d}M/\mathrm{d}t$, duplicate bursts, platform/channel & anonymized device class tracking. |
| **Track S** | `IndicPhoneticCanonicalizer` + `SCRIPT_ZSCORE_STATS` | Multilingual canonicalization & per-script Z-score alignment across EN, HI, TE, TA & Romanized Indic dialects. |
| **Track T** | `EnsembleFusionLayer` calibration ([fusion.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/fusion.py)) | LoRA shard std $\sigma_{\text{shards}}$, calibrated uncertainty & counterfactual minimal-edit hints. |
| **Track U** | `GeminiFactSynthesisClient` | Grounded plain-English forensic summary (with zero-cost deterministic offline fallback); `evaluation_tracks_detail` honestly reports `EXECUTED_*` vs `SKIPPED_FAST_MODE` / `SKIPPED_NO_API_KEY` / `NOT_TRIGGERED_FOR_DOMAIN`. |

---

## 3. Multimodal, Unstructured Ingestion & Unified `524d` Feature Extraction

1. **Multimodal & Unstructured Ingestion ([document_parser.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/utils/document_parser.py)):**
   - **Images (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.bmp`, `.tiff`):** Offline Pillow **`_analyze_image_forensics()`** computes `64-bit` perceptual `phash`, JPEG **Error Level Analysis (`ela_score`)** via `ImageChops.difference`, and **EXIF `Software`/camera tags** (`editor_tamper_flag` for Photoshop/GIMP/Canva/AI tools) before running Gemini Vision or local Tesseract OCR.
   - **Audio & Video (`.mp3`, `.wav`, `.ogg`, `.m4a`, `.aac`, `.flac`, `.mp4`, `.webm`, `.mov`, `.avi`):** Transcribes spoken claims, news tickers, and splice notes via Gemini Multimodal (with graceful offline prompt fallback when no key is set).
   - **Unstructured & Semi-Structured Documents:** `.pdf` (`pypdf` + embedded image extraction + zlib fallback), `.docx`, `.csv`/`.tsv`/`.xlsx`/`.xlsm`, `.json` (recursive `_flatten_json`), `.html`/`.htm`/`.xml`/`.rss`, `.eml`, `.txt`/`.md`/`.log`/`.rtf`.
2. **Unified `524d` Tensor ([encoder.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/encoder.py)):**
   - `[0:384]` Per-script Z-normalized unit-norm semantic vector (`BAAI/bge` or deterministic hash projection).
   - `[384:512]` Signed `128d` forensic style + Indic phonetic register (`compute_forensic_128d` strips HTML tags and samples **head + tail up to `320` tokens** (`tokens[:200] + tokens[-120:]`) so long unstructured docs keep both their lead and conclusion signatures intact).
   - `[512:524]` Bounded `12d` Track G/H epistemic & lexical scalars (`H(X)/8`, `TTR`, `HSDI`, `EPPI`, `CCI`, `entity_depth`, word length, digit ratio, caps ratio, `!` density, hedge ratio, quote ratio).

---

## 4. The 6 Exact Machine Unlearning Algorithms & Strict Isolation

Canonical IDs & names defined in `ALGORITHM_DISPLAY_NAMES` ([algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py)):

| Strategy ID | Display Name | Complexity & Mechanism | Proof Guarantee |
| :--- | :--- | :--- | :--- |
| `baseline_retrain` | **Baseline: Full Retraining from Scratch** | Drops target row(s) and refits on frozen static TF-IDF corpus. Complexity: $O(N \cdot d)$. | $L_2 = 0.0$ naive gold reference. |
| `algorithm_1_sisa` | **Algorithm 1: S3T Micro-Slice SISA (K=5 x S=10)** | Routes live records to tail slice $S=9$ and retrains only the affected `(k, s)` micro-slice head. | Sibling shards & slices untouched; localized parameter scope. |
| `algorithm_2_svm` | **Algorithm 2: Exact Cholesky-524d / Block-Woodbury** | $O(d^2)$ Givens `cholupdate(R, x, '-')` for $m=1$; Block-Woodbury `P_u` ($O(m d^2)$) for $m>1$, evaluated cleanly on unified `524d` geometry with Platt `(a,b)` refit strictly on $D \setminus D_f$. | Matches clean-room Gold Ridge down to $\|\Delta w\|_2 < 10^{-14}$, `cos=1.0`. |
| `algorithm_3_lora` | **Algorithm 3: SIFT-Mask Modular LoRA (r=8)** | Zeroes targeted domain/sub-slice Rank-8 LoRA delta $B_{k,s}$ ($O(1)$) and recomputes `SIFT-Mask` merged adapter; base $W_0$ frozen. | Sub-millisecond adapter neutralization. |
| `algorithm_5_dare_forest` | **Algorithm 5: DaRE-RF Exact Forensic Forest (140d)** | Maintains node split caches on `140d` forensic+epistemic vectors; prunes **only** tree subtrees intersecting forgotten targets ($O(\log N)$). | Exact non-linear tree parity on untouched branches. |
| `algorithm_4_hybrid` | **Algorithm 4: Unified Master Hybrid (S3T + Cholesky-524d + DaRE-RF + SIFT-LoRA)** *(Live Default & Recommended)* | **Phase 1 ERASE:** Vector/KG/Cache/`pHash`/Propagation wipe -> **Phase 2 Exact:** Cholesky-`524d`/Block-Woodbury + `140d` DaRE-RF -> **Phase 3 Structural:** `S3T` tail slice $S=9$ + `SIFT-LoRA` + Merkle Exclusion Root. *(Backward-compatible alias: `algorithm_6_proposed_hybrid`.)* | Complete authentic full-stack protocol; Live Mode (`execute_fast_live`) returns only this genuinely executed row with un-fudged `total_ms`. |

### Zero Collateral Deletions & 8-Store Zero-Trace Verification ([main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py))
- **Strict Target-ID Scoping:** `_hard_delete_target_from_all_stores()`, `QdrantVectorStore.remove_evidence_by_identifier()`, and `ChronologicalGraphEngine.purge_article()` delete by exact `news_id` / `sample_id` whenever IDs are provided (eliminating loose headline substring collisions) and return **`sibling_preservation_proof`** (`retained_other_articles_before == retained_other_articles_after`, `zero_collateral_deletions: true`).
- **8-Store Verification (`_run_zero_trace_verification`, `stores_verified: 8`):**
  1. `database_news_table` (`0 rows`)
  2. `database_training_samples` (`0 rows`)
  3. `sisa_disk_shards_csv` (`0 rows` + `purged_tombstones`)
  4. `svm_hessian_matrix` (`0 vectors` in SVM/Baseline)
  5. `vector_store_qdrant_pgvector` (`0 vectors` in Qdrant + ERASE + pgvector)
  6. `cache_and_knowledge_graph` (`0 keys/nodes`)
  7. `feature_level_524d_140d_and_media` (`0` residual rows in `cholesky_engine`, `dare_engine`, `sisa_engine`, `flagged_phash_registry`)
  8. `propagation_and_platform_traces` (`0` share/view/platform/device entries in `WebsitePropagationTracker`)
- **4-Pillar Empirical Evidence (`/api/v1/admin/evaluation-suite`) & Sparse Merkle Audit ([merkle_audit.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/merkle_audit.py)):** Evaluates Macro-F1, Weighted F1, ROC-AUC, PR-AUC, MCC, Kappa, 10-bin ECE, MCE, Brier, Log-Loss, Weight $L_2$ parity, genuine Rank-Based Wilcoxon-Mann-Whitney Empirical MIA AUC ($\approx 0.50$), Retain Utility Delta, plus chained SHA-256 & Sparse Merkle Exclusion Proofs (`DPDP_ACT_2023_GDPR_ART17`). Pre-flight suitability analysis (`analyze_article_unlearning_suitability`) computes live non-mutating Cholesky leverage telemetry and leaves post-unlearn $L_2$ / MIA fields `None` (`Pending Run`) until execution.

---

## 5. Automation, Security Hardening & Free-Tier Egress Engineering

1. **Time-Contingent Future Watchlist (`FUTURE_WATCH`):** Conditional future claims (e.g., *"Gold price will become 1.6 lakh per 10 gram gold"*) are normalized and staged in `PENDING_ADMIN_REVIEW` with `skip_ml_enrollment=True` (`enrolled_in_ml_weights=False`).
2. **24-Hour Auto-Unlearn TTL & Multi-Select Bulk Unlearn:** Quarantined `BLOCKED_HIGH_RISK_FAKE` items carry a 24h countdown (`auto_unlearn_due_at`), `Select All` bulk checkboxes (`/api/v1/admin/unlearn-batch`), and zero-schema **Hold 24h** override (`POST /api/v1/admin/news/{news_id}/hold-ttl` → `action_recommended="ADMIN_HELD_MANUAL_REVIEW"`).
3. **Proactive Retroactive Audit & Stale Queue Cleanup:**
   - **🔍 Re-Audit Published** (`POST /api/v1/admin/audit-existing-news`) re-scans existing `PUBLISHED` articles against updated 21-track rules and `>180d` temporal staleness, escalating compromised/outdated items straight to Admin queues—also triggered automatically **every 3 days** via [supabase-keepalive.yml](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/.github/workflows/supabase-keepalive.yml).
   - **🧹 Prune Stale Wire** (`POST /api/v1/admin/cleanup-stale-queue`) + `sync_live_news_feed()` keep external RSS dispatches from bloating `PENDING_ADMIN_REVIEW` while preserving all user submissions, `FUTURE_WATCH`, `HALF_TRUTH`, and held items.
4. **Network & Cyber Security Hardening:**
   - **SSRF Guard (`_assert_safe_public_url` in [news_feed.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/news_feed.py)):** Resolves DNS and blocks loopback, RFC1918 private subnets, link-local, and cloud metadata endpoints (`169.254.169.254`, `metadata.google.internal`) on `/api/v1/news/extract-url`.
   - **HTTP Security Headers & Sliding-Window Rate Limiter ([main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py)):** Enforces `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Strict-Transport-Security`, `Permissions-Policy`, `Referrer-Policy`, and `120 req/min/IP` caps (`429 Too Many Requests`) on heavy inference/unlearning POST routes.
   - **Byzantine Anchor Protection ([engine.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/engine.py)):** Guards Tier-1 sources (`PIB`, `RBI`, `ISRO`, `ECI`, `Reuters`, `AP`, `AFP`, `IMD`) with `<0.5ms` Cholesky shift checks (`force_override` required).
5. **Supabase Free-Tier (<5 GB Egress) Hygiene:**
   - `FEED_PROJECTION` uses `"text": 0, "text_preview": 1` (`LEFT(text, 280) AS text` SQL pushdown in [supabase_adapter.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/db/supabase_adapter.py)).
   - `_QUEUE_CACHE` (`120s`), `_WIRE_CACHE` (`300s`), `_EXPLORER_CACHE` (`120s`), `_LEDGER_CACHE` (`180s`), and `_BENCHMARK_CACHE` (`300s`) serve reads from RAM and invalidate immediately via `_invalidate_api_caches()` on any write.
   - `ENABLE_BACKGROUND_SYNC=false`, `SYNC_PGVECTOR_ON_BOOT=false`, `USE_PGVECTOR_REMOTE_QUERY=false` in [.env.example](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/.env.example), plus automatic SQLite WAL failover (`ResilientDBRouter` handling quota/read-only/timeout errors).

---

## 6. Complete API Endpoint Reference ([app/main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py))

| Endpoint | Method | Purpose |
| :--- | :--- | :--- |
| `/` | `GET` | Serves broadsheet UI (`enterprise_dashboard.html`) |
| `/api/v1/health` | `GET` | Cloud Run readiness, active DB engine & failover status |
| `/api/v1/news` | `GET` | Published wire feed (`FEED_PROJECTION` `LEFT(text, 280)` + `300s` cache + `?q=` search) |
| `/api/v1/news/{news_id}` | `GET` | Full article body, media forensics, and 21-track XAI (`404` after unlearn) |
| `/api/v1/news/{news_id}/claim-review` | `GET` | W3C Schema.org `ClaimReview` JSON-LD |
| `/api/v1/news/submit` | `POST` | Submit text/URL/multimodal claim -> 21-track scoring, `FUTURE_WATCH` check, online enrollment & diffusion tracking |
| `/api/v1/news/extract-document` | `POST` | Extract & run ELA/`pHash`/EXIF/OCR/audio/video/table/JSON/HTML/PDF/DOCX forensics |
| `/api/v1/news/extract-url` | `POST` | SSRF-guarded web article headline/domain/body extraction |
| `/api/v1/news/sync-live` | `POST` | Sync external RSS/API wires (15-min cooldown, tombstone check, queue-bloat guard) |
| `/api/v1/news/configure-api` | `POST` | Dynamically configure runtime news, Google Fact Check & Gemini keys |
| `/api/v1/news/search-topic` | `GET` | Live Google News topic discovery |
| `/api/v1/news/{news_id}/engage` | `POST` | Record `view`/`share`/`bookmark`/`flag` + anonymized platform/device class |
| `/api/v1/news/{news_id}/request-removal` | `POST` | Submit Citizen Right-to-be-Forgotten removal request |
| `/api/v1/user/submissions` | `GET` | Reporter submissions status list (`FEED_PROJECTION`) |
| `/api/v1/weather/live` | `GET` | Live Open-Meteo meteorological telemetry |
| `/api/v1/evidence/search` | `GET` | Embedded Qdrant HNSW cosine evidence lookup |
| `/api/v1/graph/data` | `GET` | Admin Chronological Entity Knowledge Graph nodes & edges |
| `/api/v1/auth/*` | `POST`/`GET` | Login, registration, and session role lookup |
| `/api/v1/admin/articles` | `GET` | Searchable unified catalog across `REALTIME_WIRE`, `USER_SUBMISSION`, `EXISTING_CORPUS` |
| `/api/v1/admin/article-analysis/{news_id}` | `GET`/`POST` | Article XAI + non-mutating Cholesky-524d pre-flight leverage suitability across all 6 distinct strategies |
| `/api/v1/admin/unlearning-strategy` | `GET`/`POST` | Read or switch active default unlearning algorithm across all 6 distinct strategies (`algorithm_6_proposed_hybrid` aliases to `algorithm_4_hybrid`) |
| `/api/v1/admin/unlearn` | `POST` | Live exact unlearn + Byzantine Guard + 8-store zero-trace verification + sibling preservation + propagation purge + Merkle receipt |
| `/api/v1/admin/unlearn-batch` | `POST` | Multi-select bulk unlearn (Block-Woodbury $m>1$ + batch shard purge + `process_steps`) |
| `/api/v1/admin/auto-unlearn-expired` | `POST` | Sweep expired 24h `BLOCKED_HIGH_RISK_FAKE` items (respecting `ADMIN_HELD_MANUAL_REVIEW`) |
| `/api/v1/admin/news/{news_id}/hold-ttl` | `POST` | Toggle manual 24h auto-unlearn hold override |
| `/api/v1/admin/cleanup-stale-queue` | `POST` | Prune old automated RSS clutter while keeping user submissions, `FUTURE_WATCH`, `HALF_TRUTH`, and held items |
| `/api/v1/admin/audit-existing-news` | `POST` | Proactively re-audit already-published articles for updated fakes or `>180d` staleness |
| `/api/v1/admin/label-flip` | `POST` | Exact $O(d^2)$ Cholesky label flip (`cholupdate` `-` old `+` new) |
| `/api/v1/admin/evaluation-suite` | `GET` | Complete 4-Pillar Empirical Verification Scorecard |
| `/api/v1/admin/research-demo/prepare` | `POST` | Spawn 6 isolated `copy.deepcopy()` article clones (`baseline_retrain`, `algorithm_1_sisa`, `algorithm_2_svm`, `algorithm_3_lora`, `algorithm_5_dare_forest`, `algorithm_4_hybrid`) |
| `/api/v1/admin/research-demo/run` | `POST` | Unified all-6 benchmark (`run_all=true`), checked subset, or single clone with `process_steps` |
| `/api/v1/admin/research-demo/{sandbox_id}` | `GET`/`DELETE` | Inspect or dispose of Research Demo sandbox |
| `/api/v1/admin/model-probe` | `POST` | Probe active model residual memory (`ZERO_RESIDUAL_MEMORIZATION`) |
| `/api/v1/admin/copilot` | `POST` | **`smritishuddhiAI`** context-aware assistant (`ttl_audit`, `future_claims`, `api_audit`, `recommend_model`, `analyze_mia`, `queue_summary`, `inspect_db`, `unlearn_top`, free-form Q&A) |
| `/api/v1/admin/queue`, `/api/v1/admin/requests` | `GET`/`POST` | Cached editorial/quarantine/removal queues & counts |
| `/api/v1/admin/unlearning-ledger`, `/api/v1/admin/db-explorer`, `/api/v1/stats` | `GET` | Audit ledger (privacy-masked titles), shard sizes, cache stats, & telemetry counts |
| `/api/v1/admin/unlearned-history`, `/api/v1/admin/unlearned-history/{id}/restore` | `GET`, `POST` | Recoverable unlearned history vault & 1-click restoration (tombstone clear + ML re-enrollment) |

---

## 7. Local Deployment & Step-by-Step Implementation Runbook

- **Full Runbook Reference:** See Chapter 9 of [SMRITI_SHUDDHI_TECHNICAL_ENCYCLOPEDIA.txt](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/docs/SMRITI_SHUDDHI_TECHNICAL_ENCYCLOPEDIA.txt) and [DEPLOYMENT.md](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/DEPLOYMENT.md).

### Quick Local Launch (Offline SQLite + Embedded HNSW Profile — `$0` Cloud Dependencies)
```powershell
git clone https://github.com/HarshithGadipelli/SmritiShuddhi.git
cd SmritiShuddhi
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
# In .env set USE_LOCAL_DB_ONLY=true (or keep DATABASE_URL blank) for instant local SQLite WAL boot
python -c "import runpy; m = runpy.run_path('app/utils/preload_models.py'); m['ensure_models_cached'](); m['ensure_initial_sisa_shards']()"
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
*(Or simply run `.\scripts\start_project.ps1` on Windows. Open `http://127.0.0.1:8000` for the UI and `http://127.0.0.1:8000/docs` for Swagger API docs. Do **not** use a static editor Live Server extension — FastAPI Uvicorn must serve `/api/v1/*` and `/ws`.)*

### Verify Locally Before Pushing
```powershell
python tests/test_unlearning_exactness.py
# Expected output: ALL_EXACTNESS_AND_ARCHITECTURE_TESTS_PASSED
```

---

## 9. Official Corporate Document Forensics, Unlearned Recovery & Enterprise Low-Egress Architecture

### A. Official Corporate & Uploaded PDF Classification Accuracy
To guarantee that legitimate regulatory filings (e.g., BSE/NSE SEBI LODR corporate results such as Dodla Dairy Limited filings) and structured official documents are classified accurately as `REAL` (`LOW_RISK_FACTUAL`) while preserving sensitivity to actual scams:
- **Word-Boundary Graph Safety ([graph_store.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/graph_store.py))**: Historical contradiction checks use strict `\b` word-boundary regexes + currency context so legitimate corporate phrases like `"Reserve Bank"` never match substring `"ban"`.
- **Corporate Stylometry & Acronym Tolerance ([lora_sisa.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/lora_sisa.py))**: Standard regulatory disclaimers (`"Forward-looking statements..."`) are exempted from `"forward to all"` WhatsApp hoax matching, and institutional/regulatory documents (`SEBI`, `LODR`, `BSE`, `NSE`, `EBITDA`, `PAT`, `FSSAI`, `ISO 22000`) use consensus shrinkage rather than out-of-distribution LoRA variance spikes.
- **Tight Topical Debunk Relevance ([vector_store.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/vector_store.py))**: Generic financial terms (`"limited"`, `"financial"`, `"rupees"`, `"quarter"`, `"crore"`) are excluded from shallow overlap matching so benign filings never falsely match unrelated `OFFICIAL_DEBUNK` vectors.

### B. Confidence-Gated Active Learning, Unlearned History Vault & Recovery
- **Confidence-Gated Online Learning ([main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py#L1357-L1378), [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py#L1864-L1900))**:
  - **Verified `PUBLISHED` articles (`label = 0`)** AND **high-confidence grounded fakes (`p_fake >= 0.78`, `label = 1`)** are learned online (`Cholesky cholupdate('+')`, `DaRE-RF`, `S3T` tail micro-slice `S=10`, `SISA`, `SVM`) so real-time detection continually adapts to emerging entities and new hoax campaigns symmetrically.
  - **Uncertain / Ambiguous / Future claims (`FUTURE_WATCH`, `HALF_TRUTH`, `PENDING_ADMIN_REVIEW`)** remain staged in the database without polluting ML weights until editorial resolution (`approve_news` executes `label_flip_exact` + `label=0` enrollment).
- **Isolated Cold-Storage Backup Vault & Exact Unlearning**:
  - Before any manual, batch, or automated 24h TTL unlearn (`MODEL_AUTO_UNLEARN`), a compact `zlib`-compressed recovery snapshot (`payload_z`) is archived under `settings_col` (`setting_key="unlearned_history_vault"`, capped at latest 50 records).
  - While unlearned, active `Cholesky-524d`, `DaRE-RF`, `S3T/SIFT-LoRA`, `SISA`, `SVM`, `emb_cache.npz`, CSV partitions, Qdrant HNSW, NetworkX `DiGraph`, and `/model-probe` hold **zero residual trace** (`residual_influence_score = 0.0`, `L2 < 10^-14`).
  - If unlearned by mistake, an Admin clicks **♻️ Restore Article** (`POST /api/v1/admin/unlearned-history/{id}/restore`), which clears `purged_sample_ids`, `purged_title_hashes`, and `purged_tombstones`, decompresses `payload_z`, re-runs 21-track scoring, and restores cleanly.

### C. Enterprise Supabase Zero-Egress Shield & Outage Continuity
1. **Immediate Outage Continuity (`USE_LOCAL_DB_ONLY=true`)**: Setting `USE_LOCAL_DB_ONLY=true` (or `DISABLE_SUPABASE_TEMPORARILY=true`) in Cloud Run env bypasses remote Supabase PostgreSQL at boot in `< 1 ms` and serves seamlessly on persistent Local SQLite WAL + Qdrant HNSW.
2. **Quota/Pause Circuit Breaker ([supabase_adapter.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/db/supabase_adapter.py) & [db.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/db.py))**: Paused, billing-restricted, or over-egress responses (`paused`, `billing`, `quota`, `egress`, `402`, `suspended`, `timeout`) immediately trip failover to Local SQLite WAL without repeated retry stalls.
3. **Permanent `< 500 MB/month` Egress Reduction**:
   - `SKIP_SCHEMA_INIT_ON_BOOT=true`: Runs a 1-byte `SELECT 1 FROM news LIMIT 1` check on cold start instead of re-sending full DDL migrations.
   - `WebsitePropagationTracker` operates purely on its in-memory propagation registry (zero per-inference SQL `$regex` scans).
   - Passive `view` engagement clicks update memory telemetry instead of firing per-click `UPDATE news` SQL writes against Supabase.
   - `unlearning_ledger` rows store `results: []` in SQL (cutting ledger row payload by ~95%).
   - Cloudflare Workers edge proxy ([cloudflare/src/index.ts](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/cloudflare/src/index.ts)) caches `GET /api/v1/news` and `GET /api/v1/health` at the edge (`s-maxage=45, stale-while-revalidate=120`), while bypassing cache for all admin/submission mutations.

