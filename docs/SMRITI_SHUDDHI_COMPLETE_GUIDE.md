# Smriti Shuddhi — Complete Technical & Operational Guide

> **Smriti Shuddhi** (*"Purification of Memory"*) is a bilingual/multilingual (English, Hindi, Telugu, Tamil, Hinglish/Tenglish/Tanglish) **21-Track Fake News Verification** and **Cryptographically Verifiable Exact Machine Unlearning** newsroom platform.
>
> It pairs a printed-broadsheet **Reporter Front Page & Verification Desk** for journalists and readers with an **Admin Forensic Workbench & Exact Unlearning Lab** capable of stripping a retracted, stale, or poisoned article's mathematical weight influence from every neural, algebraic, tree, vector, graph, and cache layer—leaving zero residual gradient (`||w_u - w_gold||_2 < 10^-14`) and an immutable SHA-256 Merkle exclusion receipt.

---

## Table of Contents
1. [Plain-English Overview (For Journalists, Editors & Stakeholders)](#1-plain-english-overview)
2. [Role-Based Access Architecture (Reporter Desk vs. Admin Workbench)](#2-role-based-access-architecture)
3. [End-to-End Platform Workflow](#3-end-to-end-platform-workflow)
4. [Time-Contingent Future Predictions (Future Forecast Watchlist)](#4-time-contingent-future-predictions)
5. [The 21-Track Fake News Detection Engine (Tracks A–U + Bayesian MoE Fusion)](#5-the-21-track-fake-news-detection-engine)
6. [Unified 524-Dimensional Feature Geometry & Backbone Design](#6-unified-524-dimensional-feature-geometry)
7. [Which Models Hold Article Influence & How Unlearning Removes It](#7-which-models-hold-article-influence--how-unlearning-removes-it)
8. [The 6 Exact Machine Unlearning Algorithms](#8-the-6-exact-machine-unlearning-algorithms)
9. [Live Unlearning Mode vs. Research Demo Mode (6-Clone Sandbox)](#9-live-unlearning-mode-vs-research-demo-mode)
10. [24-Hour Auto-Unlearn Policy & Bulk Multi-Select Operations](#10-24-hour-auto-unlearn-policy--bulk-multi-select-operations)
11. [Four-Pillar Empirical Verification & Merkle Cryptographic Receipts](#11-four-pillar-empirical-verification--merkle-cryptographic-receipts)
12. [`smritishuddhiAI` Operations Copilot & External API Integrations](#12-smritishuddhiai-operations-copilot--external-api-integrations)
13. [Cloud Deployment, Storage & Free-Tier Zero-Egress Hygiene](#13-cloud-deployment-storage--free-tier-zero-egress-hygiene)
14. [File-by-File Codebase Reference Map](#14-file-by-file-codebase-reference-map)

---

## 1. Plain-English Overview

Modern AI newsrooms face two unsolved problems:

1. **Detection Without Hallucination**: A single classifier cannot reliably separate genuine breaking journalism, genuine satire, manipulated partial-truths, recycled old headlines, and plausible future market predictions.
   - **Smriti Shuddhi solves this** by passing every dispatch through **21 specialized forensic checks (Tracks A–U)**—combining frozen Transformer semantics, vector fact-archive matching, chronological knowledge graphs, quantitative macroeconomic sanity checks (e.g., INR/USD, Sensex, MCX Gold, IMD weather), atomic sub-claim breakdown, adversarial homoglyph defense, and live fact-checking registries—before combining them via a calibrated Bayesian Mixture-of-Experts fusion layer.

2. **The "Right to Be Forgotten" & Poisoned Model Cleanup**: Deleting a retracted fake article from SQL/NoSQL storage is **not enough**. If the model already learned from that article's headline, entities, or phrasing, traces of that misinformation stay inside the AI weights, decision boundaries, retrieval vectors, knowledge graph edges, and response caches.
   - **Smriti Shuddhi solves this** with **Exact Machine Unlearning**. Rather than blindly wiping the whole model or retraining from scratch every hour, it executes targeted surgical erasure across **every active memory store** in milliseconds—and proves computationally (`Weight L2 Parity`, `Empirical MIA AUC ≈ 0.50`, `Zero Residual Gradient`) and cryptographically (`SHA-256 Merkle Exclusion Root`) that the unlearned article behaves as if the AI had never seen it.

---

## 2. Role-Based Access Architecture

The UI ([enterprise_dashboard.html](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/templates/enterprise_dashboard.html) & [dashboard.js](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/static/dashboard.js)) cleanly enforces two distinct newsroom workspaces:

### A. Citizen / News Reporter Workspace (`USER` / `REPORTER`)
- **Reporter Front Page Desk (`#reporterFrontPageCard`)**: Clean newspaper masthead with topic filtering, headline search, AI voice narration briefing, and a clickable broadsheet reader modal displaying full XAI evidence breakdown without translucent UI overlap.
- **Submit & Scan News Desk**: Empty placeholder-guided form (`#headlineInput`, `#bodyInput`, `#sourceInput`, `#authorInput` — no silent prefilled defaults) supporting text, category tags, multi-file forensic upload (PDF/TXT/DOCX/Images), optional URL corroboration, and explicit click-to-fill *Quick Test Scenarios*.
- **My Submissions**: Live status view of dispatches submitted by the logged-in reporter (`VERIFIED / ENROLLED`, `FUTURE_WATCH`, `BLOCKED`, `PENDING_ADMIN_REVIEW`, or `UNLEARNED`).
- **Restricted from Reporters**: Reporters do **not** see the Knowledge Graph visualization, Live Wire manual sync controls, Admin Live Wire triage stream, API Settings modal, `smritishuddhiAI` copilot, or Machine Unlearning controls.

### B. Chief Editor / Admin Workspace (`ADMIN`)
Admins unlock all full-stack observability and surgical unlearning controls via `.admin-only-ui` / `.admin-only-tab`:
- **Knowledge Graph Explorer**: Chronological entity-event relationship inspector (`NetworkX` / optional Neo4j).
- **Live Wire Stream & Manual Sync**: RSS & financial wire ingestion console with instant 21-track scoring.
- **Admin Live Unlearning Workbench**:
  - Multi-select checkboxes + `Select All` + `Bulk Unlearn Checked` across Blocked, Half-Truth, Verified, and Reported/Future queues.
  - 24-Hour Auto-Unlearn TTL countdown badges (`Auto-Unlearn in Xh Ym`), manual **`Hold 24h`** override, and manual TTL sweep trigger.
  - Live Auto-Best Model Selector & **Step-by-Step Execution Process Pipeline (`#liveChosenProcessCard`)** showing exactly what phase ran during live erasure.
  - Interactive Model Residual Memory Probe & Four-Pillar Empirical Verification Dashboard.
  - Immutable Merkle Cryptographic Audit Ledger.
- **Admin Research Demo Sandbox (6-Clone Evaluator)**: Isolated deep-copy evaluation comparing all 6 distinct unlearning methods simultaneously on identical cloned article memory without mutating production telemetry or live model weights.
- **`smritishuddhiAI` Copilot**: Context-aware operations assistant inspecting live queue telemetry, 24h TTL expiry, `FUTURE_WATCH` claims, external API readiness, active target XAI, and 4-Pillar parity.

---

## 3. End-to-End Platform Workflow

```mermaid
flowchart TD
    A["1. Journalist Submits Dispatch / Live Wire RSS Ingest"] --> B["2. Track M Adversarial Sanitization & Track S Dialect Normalization"]
    B --> C["3. Unified 524d Tensor Construction (384d + 128d + 12d)"]
    C --> D["4. Tracks A–U Parallel Forensic Execution (Content, Context, KG, Quant, Prop, External APIs)"]
    D --> E{"5. Track T & Ensemble Fusion Routing"}

    E -- "Future Price / Prediction Forecast (No Coercive Hoax)" --> F["Stage in DB as FUTURE_WATCH / PENDING_ADMIN_REVIEW (skip_ml_enrollment=True)"]
    E -- "High Fake Risk (P_fake >= 0.70)" --> G["Quarantine as BLOCKED (24h Auto-Unlearn Countdown Starts) + Enroll Reversible Trace if Tested"]
    E -- "Verified Credible (P_fake <= 0.30)" --> H["Publish to Broadsheet Front Page + Enroll in Cholesky/SVM/DaRE/SISA/LoRA/Qdrant/KG"]
    E -- "Partial / Half-Truth (0.30 < P_fake < 0.70)" --> I["Stage for Fact Review (skip_ml_enrollment=True)"]

    F --> J["Visible in Verification Queues & smritishuddhiAI Future Audit; Zero Weight Contamination"]
    G --> K["24h TTL Timer Expires OR Admin Triggers Single/Bulk Unlearn"]
    H --> L["Admin Triggers Retraction Unlearn (or Hold 24h Exempts From TTL)"]

    K --> M["6. Exact Unlearning Execution (Algorithm 4 Unified Master Hybrid / Auto-Best Strategy)"]
    L --> M
    M --> N["7. Physical Hard Delete + Purge Cholesky/Woodbury, DaRE-RF, SISA S=10, SIFT-LoRA, Qdrant, KG, Cache"]
    N --> O["8. Four-Pillar Verification & SHA-256 Merkle Exclusion Receipt Logged"]
```

### Step-by-Step Operational Lifecycle
1. **Input & Sanitization**: Reporter input (headline, body, source, author, URL, or uploaded attachment parsed by [document_parser.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/utils/document_parser.py)) is scrubbed for invisible Unicode homoglyphs, zero-width spoofing, and prompt-injection payloads (`Track M`).
2. **Feature Encoding**: `MultilingualRegionalEncoder` ([encoder.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/encoder.py)) canonicalizes English, Devanagari (Hindi), Telugu, Tamil, and Hinglish/Tenglish/Tanglish transliterations (`IndicPhoneticCanonicalizer`) into the deterministic **`524d` feature tensor**.
3. **21-Track Scoring & Bayesian MoE Fusion**: [main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py) (`execute_hybrid_inference`) orchestrates Tracks A–U plus Cholesky `524d` and DaRE-RF `140d` heads, merging 5 pillars (`s_content`, `s_context`, `s_knowledge`, `s_propagation`, `s_source`) inside [fusion.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/fusion.py).
4. **Intelligent Routing & Enrollment Protection**:
   - Authentic articles are enrolled incrementally (`online_learn_article`) into parametric/non-parametric stores (`CholeskyExactStreamEngine`, `DecrementalClosedFormSVMEngine`, `DaRERandomForestEngine`, `SISADataPartitioningEngine`, `ModularLoRADeactivationEngine`), Qdrant vectors, NetworkX Knowledge Graph, and SISA CSV shards.
   - **Critical Safeguard**: Time-contingent future forecasts (`FUTURE_WATCH`) and partial half-truths (`HALF_TRUTH`) set `skip_ml_enrollment=True` so they **never** pollute model weights while awaiting resolution.
5. **Unlearning & Proof**: When an Admin executes unlearning (single, bulk checkbox selection, or automated 24-hour TTL purge), `purge_residual_target_traces` and `_hard_delete_target_from_all_stores` execute mathematical + physical erasure, emit a step-by-step `process_steps` execution trace, update live telemetry counts (`_invalidate_api_caches`), and append a verifiable Merkle receipt.

---

## 4. Time-Contingent Future Predictions

A subtle failure mode in traditional fake-news classifiers is **misclassifying conditional future predictions**—for example:
> *"Gold price will become 1.6 lakh per 10 gram gold"*

This claim is neither an already-proven historical hoax nor a verified present fact: MCX 24K gold might currently trade around the historical baseline, making a raw ratio check look anomalous, yet the sentence is explicitly framed in future/projected tense.

### How Smriti Shuddhi Handles Future Claims Cleanly
1. **Unit & Scale Normalization (`app/retrieval/knowledge_base.py`)**:
   - `QuantitativeAnomalyEngine` normalizes Indian numbering units (`lakh` -> $\times 100{,}000$, `crore` -> $\times 10{,}000{,}000$, `k` -> $\times 1{,}000$) when parsing gold/commodity prices so *"1.6 lakh per 10 gram"* is accurately parsed as `160,000 INR / 10g` instead of misreading `"1.6"`.
2. **Future-Tense vs. Coercive Hoax Disambiguation**:
   - The engine checks future modal/forecast phrasing (`will become`, `will reach`, `expected to`, `forecast`, `projected`, `by 2026/2027`, etc.) alongside absence of coercive scam triggers (`share before deleted`, `forwarded as received`, `guaranteed free money`, `secret govt circular`).
   - When future-framed without coercive hoax framing, `QuantitativeAnomalyEngine` flags `FUTURE_COMMODITY_PROJECTION` without triggering a hard fake rejection, and `ZeroKnowledgeDisambiguator` routes to `STAGE_FUTURE_FORECAST_WATCH`.
3. **Database Staging Without Weight Contamination (`app/models/fusion.py` & `app/main.py`)**:
   - Fusion classifies the item as `FUTURE_FORECAST_WATCH` / `UNVERIFIED_FUTURE_FORECAST` and sets `skip_ml_enrollment=True`.
   - `app/main.py` stores the record in the `news` table (`tag="FUTURE_WATCH"`, `status="PENDING_ADMIN_REVIEW"`, `action_recommended="STAGE_IN_WATCHLIST_WITHOUT_ML_TRAINING"`), sets `enrolled_in_ml_weights=False`, and **skips** `online_learn_article()`, Qdrant indexing, and SISA shard CSV writes.
   - **Result**: No false permanent ban, no model weight poisoning, full audit visibility in the Verification Queue and `smritishuddhiAI` (`future_claims`), and effortless cleanup once the real-world date/price resolves.

---

## 5. The 21-Track Fake News Detection Engine

`execute_hybrid_inference` in [main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py) runs **21 forensic tracks (Tracks A–U)** grouped into 5 Bayesian MoE pillars (`config.py` thresholds: `FAKE_THRESHOLD_HIGH = 0.70`, `FAKE_THRESHOLD_LOW = 0.30`):

| Track | Module / Component | Models, Methods & Tools Used | Primary Role in Workflow |
| :--- | :--- | :--- | :--- |
| **Track A** | Stylistic Intention Parsing (`app/models/lora_sisa.py`) | Frozen `DeBERTa-v3-xsmall` backbone + PyTorch Rank-8 LoRA SISA shards (`s3t_micro_slices`) | Scores sensationalism, manipulative framing, and domain stylistic anomalies (`s_style`). |
| **Track B** | Dynamic Semantic Vector Retrieval (`app/retrieval/vector_store.py`) | `BGE` / `MultilingualRegionalEncoder` embeddings + Qdrant HNSW + optional Supabase `pgvector` | Cosine similarity retrieval against verified news and known hoax corpus (`s_fact`). |
| **Track C** | Chronological Knowledge Graph (`app/retrieval/graph_store.py`) | Embedded `NetworkX` SPO graph + optional Neo4j driver | Detects timeline contradictions and entity-relation anomalies (`s_context`). |
| **Track D** | Quantitative Time-Series KB (`app/retrieval/knowledge_base.py`) | `QuantitativeAnomalyEngine` (INR/USD, Sensex, MCX Gold with `lakh`/`crore` normalization, Brent Crude, IMD weather, thermodynamics, sports/box office) | Catches physically or macroeconomically impossible claims while deferring `FUTURE_COMMODITY_PROJECTION` to `FUTURE_WATCH` (`s_quant`). |
| **Track E** | Propagation Dynamics (`app/retrieval/knowledge_base.py`) | `PropagationAnalyzer` | Inspects virality velocity hints, forwarding chains, and source trustworthiness (`s_propagation`, `s_source`). |
| **Track F** | Internal Evidence Archive | `InternalEvidenceEngine` | Corroborates against verified local newsroom knowledge archive. |
| **Track G** | Entity Specificity & Vagueness | `EntitySpecificityAnalyzer` | Measures named entity depth vs. vague anonymous attributions (`entity_depth`). |
| **Track H** | Evidentiary Justification & Stance | `HSDI`, Shannon Entropy $H(X)$, `TTR`, `EPPI`, `CCI`, `HeadlineStanceAnalyzer` | Quantifies clickbait headline-body divergence (`HSDI`), panic pressure (`EPPI`), and crisis extremity (`CCI`). |
| **Track I** | Zero-Day Breaking Protocol | `BreakingCorroborationEngine` (`CSCI` + Token-Jaccard `>0.82` Dedup) | Prevents false blocking of genuine breaking news and collapses copy-paste syndicated bot clusters into `Effective_Sources = 1.0`. |
| **Track J** | Atomic Fact Decomposition | `SubclaimDecompositionEngine` | Breaks compound articles into atomic claims to isolate `HALF_TRUTH` / `PARTIALLY_TRUE_MISLEADING` manipulation inside mostly real stories. |
| **Track K** | Zero-Knowledge Triad Disambiguator | `ZeroKnowledgeDisambiguator` | Separates authentic scoops, hoaxes, future forecasts (`STAGE_FUTURE_FORECAST_WATCH`), and insufficient-evidence claims. |
| **Track L** | Multimodal Asset & Provenance | `MultimodalForensicsEngine` + Schema.org `ClaimReview` JSON-LD + EXIF/OCR parser | Extracts image metadata, OCR text from uploads, and structures machine-readable provenance. |
| **Track M** | Adversarial Defense & Sanitization | `AdversarialDefense` + `IndicPhoneticCanonicalizer` | Strips zero-width characters, confusable Unicode homoglyphs, leetspeak, Indic phonetic spellings, and prompt-injection attempts prior to NLP encoding. |
| **Track N** | Structured NER, SPO Triples & Wikidata | `StructuredNER` | Extracts Subject–Predicate–Object triples and checks entity plausibility against Wikidata/KG patterns. |
| **Track O** | Real-Time Meteorological Telemetry (`app/retrieval/external_verifiers.py`) | `LiveWeatherVerifier` via **Open-Meteo** API | Cross-checks extreme weather/rainfall/temperature claims against real telemetry without paid keys. |
| **Track P** | International Fact-Checking Registry (`external_verifiers.py`) | `LiveFactCheckClient` (**Google Fact Check Tools API** + IFCN RSS) | Queries known debunk registries when configured. |
| **Track Q** | Live Wire & Market Corroboration (`external_verifiers.py`) | `LiveCorroborationClient` (RSS wires + market endpoints / **Guardian** / **GNews** / **TheNewsAPI**) | Corroborates fresh headlines against live wire dispatches. |
| **Track R** | Website Propagation Diffusion | `WebsitePropagationTracker` | Estimates online cross-domain diffusion velocity ($dM/dt$). |
| **Track S** | Multilingual Dialect Grounding (`app/retrieval/encoder.py`) | `IndicPhoneticCanonicalizer` + `SCRIPT_ZSCORE_STATS` | Normalizes EN, Hindi (HI), Telugu (TE), Tamil (TA), Hinglish/Tenglish/Tanglish into unified feature space. |
| **Track T** | Epistemic Calibration & Uncertainty | Ensemble calibration + SISA shard score variance (`shard_scores`, LoRA std) | Quantifies model uncertainty, calibrated $P_{\text{fake}}$, ECE, and Brier behavior. |
| **Track U** | Gemini XAI Synthesizer (`external_verifiers.py`) | `GeminiFactSynthesisClient` (`GEMINI_API_KEY`) with deterministic fallback | Synthesizes crisp human-readable forensic explanations and counterfactual takeaways; `evaluation_tracks_detail` honestly tracks `EXECUTED_*` vs `SKIPPED_*`. |

*(Plus fast parametric heads **Track A2 (`CholeskyExactStreamEngine` 524d)** and **Track A3 (`DaRERandomForestEngine` 140d)** feeding pre-fusion ensemble signals.)*

---

## 6. Unified 524-Dimensional Feature Geometry

Previous unlearning prototypes suffered from **silent feature-space drift** whenever `TfidfVectorizer` dynamically recomputed `idf_` weights after each deletion (`||w_u - w_gold||_2` degraded silently).

**Smriti Shuddhi freezes geometry across two layers** ([encoder.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/encoder.py) & [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py)):

1. **Frozen Static TF-IDF Matrix (Legacy Reference)**: Fitted **once** on the base corpus; never refit during incremental learn or `baseline_retrain` / SVM downdates.
2. **Unified Immutable `524d` Tensor (`encode_unified_524d`)**:
   - **Dims `[0 : 384]` (`384d`)**: Multilingual semantic embedding (`BGE` / deterministic dense hash fallback) with **per-script Z-score normalization** (`_zscore_by_script`) using `SCRIPT_ZSCORE_STATS` across `en`, `hi`, `te`, `ta`, and transliterated Latin Indic (`hinglish`) after `IndicPhoneticCanonicalizer`.
   - **Dims `[384 : 512]` (`128d`)**: Signed forensic style & phonetic register (`compute_forensic_128d` using BLAKE2b token registers `[0..111]` and MD5 Indic phonetic codes `[112..127]`).
   - **Dims `[512 : 524]` (`12d`)**: Bounded Track G/H epistemic & lexical scalars (`compute_epistemic_12d`):
     `[H(X)/8, TTR, HSDI, EPPI, CCI, entity_depth, avg_word_len/12, digit_ratio, upper_ratio, excl_density, hedge_ratio, quote_ratio]`.
3. **DaRE-RF Slice (`140d`)**: Concatenates the **`128d` forensic register + `12d` epistemic vector** (`524d[384:524]`) so tree split thresholds stay deterministic and drift-free.

---

## 7. Which Models Hold Article Influence & How Unlearning Removes It

> **Question Answered**: *"When an article is published, which main model(s) carry its learned state, and does unlearning genuinely purge that influence?"*

### 1. Frozen Foundation Backbones (**Never Mutated by Citizen Articles**)
- `FrozenDebertaBackbone` (`DeBERTa-v3-xsmall`, `requires_grad=False`)
- `MultilingualRegionalEncoder` (`BGE` / canonical hash projection)
Because these foundational encoders are strictly frozen, incoming news never leaks into the shared pretrained language trunk.

### 2. Mutable Models & Memory Stores That Hold Article Influence (**Targeted by Unlearning**)
When an enrolled article is learned via `online_learn_article` ([algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py)), its mathematical trace lives in **six concrete model layers** plus **four retrieval/persistence stores**:

| Layer / Store | State Mutated Upon Publish | How Unlearning Removes Influence |
| :--- | :--- | :--- |
| **`CholeskyExactStreamEngine` (`524d`)** | Upper-triangular Cholesky factor $R$ ($H = X^T X + \lambda I = R^T R$), correlation vector $C = X^T y$, weights $w$, row cache `X_matrix` / `y_vector` | **Single (`m=1`)**: Exact $O(d^2)$ rank-1 Cholesky downdate `cholupdate(R, x, '-')` + $C \leftarrow C - x y$, triangular solve $R^T R w = C$. **Batch (`m>1`)**: Exact Block-Woodbury purge `P_u`. Drift vs gold Ridge: `||w_u - w_gold||_2 < 10^-14`. |
| **`DecrementalClosedFormSVMEngine` (`320d`)** | Closed-form $H^{-1}$, linear classifier `weights`, sample map | Rank-1 Sherman-Morrison-Woodbury $H^{-1}$ downdate + weight recomputation matching gold retrain. |
| **`DaRERandomForestEngine` (`140d`)** | Random Forest feature matrix `X_140`, labels `y_bin`, leaf node index histograms | Removes target index rows and **subtrees affected only along split paths touching the forgotten rows**; non-intersecting tree branches remain untouched. |
| **`SISADataPartitioningEngine` ($K=5 \times S=10$)** | Partition CSV slice assignment inside `shard_data[k]` and shard estimator `shard_models[k]` | Drops target row IDs from affected shard CSV/partition(s) and **retrains only the affected shard(s) / tail micro-slice** (`O(N/K)` or `O(N / (K*S))`), leaving sibling shards 100% untouched. |
| **`ModularLoRADeactivationEngine` + PyTorch SISA LoRA** | Domain Rank-8 low-rank matrix `B`, bias vector, and shard `adapter_model.pt` weights ([lora_sisa.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/lora_sisa.py)) | **SIFT-Mask** zeroes the target domain/sub-slice adapter delta immediately while `purge_sisa_shards` physically removes target rows and updates affected shard adapter checkpoints. |
| **`BaselineFullRetrainEngine`** | Corpus dataframe + Ridge/LogReg weights | Removes target rows and refits on frozen feature geometry (`L2 = 0.0` Gold Reference). |
| **Vector / Graph / Cache / SQL Stores** | `Qdrant` / optional `pgvector`, `NetworkX` SPO graph edges, `Redis` / `LocalMemoryCache`, Supabase/SQLite `news`, `training_samples`, `removal_requests` | `_hard_delete_target_from_all_stores` deletes vectors by `point_id`/metadata, prunes orphan graph nodes/edges, flushes caches (`purge_news_cache` & `_invalidate_api_caches`), hard-deletes rows, and forces live counters (`news_count`, `shards`, `merkle_audit`) to refresh immediately. |

*(And as noted in Section 4, any item routed to `FUTURE_WATCH` or `HALF_TRUTH` sets `skip_ml_enrollment=True` so it **never enters** the six model layers above in the first place.)*

---

## 8. The 6 Exact Machine Unlearning Algorithms

All display names and benchmark metrics are unified cleanly under `ALGORITHM_DISPLAY_NAMES` in [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) and synchronized across [main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py), [enterprise_dashboard.html](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/templates/enterprise_dashboard.html), and [dashboard.js](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/static/dashboard.js) (zero duplicate algorithm entries; legacy `algorithm_6_proposed_hybrid` resolves to `algorithm_4_hybrid` via `STRATEGY_ALIASES`):

| ID | Canonical UI & API Display Name | Mathematical Mechanism & Complexity | Role |
| :--- | :--- | :--- | :--- |
| `baseline_retrain` | **Baseline: Full Retraining from Scratch** | Drops target rows from corpus and refits classifier cleanly on frozen feature geometry. Complexity: $O(N \cdot d)$. | Gold reference ($L_2 = 0.0$, 100% params updated). |
| `algorithm_1_sisa` | **Algorithm 1: S3T Micro-Slice SISA (K=5 x S=10)** | Routes live/target rows into tail micro-slice $S=9$ inside $K=5$ shards ($S=10$ S3T slices) & retrains **only** the affected `(k, s)` micro-slice head. | Bounded retraining isolation (zero sibling contamination). |
| `algorithm_2_svm` | **Algorithm 2: Exact Cholesky-524d / Block-Woodbury** | On unified `524d` geometry: Rank-1 Cholesky downdate `cholupdate(R, x, '-')` in $O(d^2)$ for `m=1`; Block-Woodbury `P_u` in $O(m d^2)$ for `m>1`, evaluated directly on `524d`. | Ultra-fast machine-precision exact algebraic erasure (`L2 < 10^-14`). |
| `algorithm_3_lora` | **Algorithm 3: SIFT-Mask Modular LoRA (r=8)** | SIFT-Masks the target domain sub-slice Rank-8 LoRA matrix delta ($O(1)$) and recomputes consensus merged adapter (`W_0` frozen). | Instant domain/peft adapter neutralization without full tuning. |
| `algorithm_5_dare_forest` | **Algorithm 5: DaRE-RF Exact Forensic Forest (140d)** | Maintains cached split thresholds & leaf histograms across `140d` forensic+epistemic vectors; prunes **only** tree subtrees traversed by deleted samples. | Exact non-linear tree-ensemble unlearning. |
| `algorithm_4_hybrid` | **Algorithm 4: Unified Master Hybrid (S3T + Cholesky-524d + DaRE-RF + SIFT-LoRA)** | **3-Phase Atomic Protocol**: **(1) ERASE** Qdrant/`pgvector`/Graph/Redis; **(2) Exact Parametric Purge** via Cholesky-524d / Block-Woodbury (`m>1`) + DaRE-RF (`140d`); **(3) Structural S3T Tail Slice + SIFT-Mask LoRA + Merkle Exclusion Root**. | **Recommended Live Default**: Complete authentic full-stack protocol; Live Mode runs only this strategy with un-fudged `total_ms` and no fabricated sibling rows. |

### Step-by-Step Process Pipeline (`process_steps`)
Every execution—whether **Live Mode** (shown in `#liveChosenProcessCard`) or **Research Demo Mode** (shown across `#researchDemoProcessGrid` for all 6 distinct clones)—returns structured `process_steps` (`step`, `title`, `detail`, `status`) so Admins see **every concrete computational phase** actually executed (not generic status spinners).

---

## 9. Live Unlearning Mode vs. Research Demo Mode (6-Clone Sandbox)

> **Design Answer**: *"Do we need separate clone executions in Research Demo Mode, or a unified Spawn-6-Clones comparison workflow?"*

### Why Research Demo Uses **One Unified 6-Clone Comparison** by Default
Your requirement is to compare **how all 6 distinct non-duplicate unlearning models behave on the exact same article under identical conditions** (speedup, accuracy preservation, Weight $L_2$ parity, Wilcoxon Rank-MIA AUC, % parameters changed, and step-by-step trace).

- Running **one unified "Spawn 6 Isolated Clones & Compare All 6"** flow solves that cleanly in a single click:
  1. Backend `ResearchDemoSandboxManager` creates **6 independent `copy.deepcopy()` model snapshots** (`baseline_retrain`, `algorithm_1_sisa`, `algorithm_2_svm`, `algorithm_3_lora`, `algorithm_5_dare_forest`, `algorithm_4_hybrid`) seeded with cloned copies of the selected article—**completely isolated from live production DB & live model weights**.
  2. Each clone runs unlearning independently on identical cloned input, preventing Model A's weight edits from contaminating Model B's "before" state.
  3. The UI displays the full **6-Model Comparison Table**, **Four-Pillar Empirical Summary**, and **6-Card Side-by-Side Execution Process Grid (`#researchDemoProcessGrid`)** together.
- **Should separate individual clone buttons clutter the main page?** **No.** Separate single-algorithm re-runs are tucked cleanly inside an expandable `<details class="research-advanced-details">` drawer (`Advanced Option: Compare a Custom Subset or Re-run Any Single Clone Separately`) so power users can still isolate one clone for debugging without cluttering the primary workflow.
- **Important Difference from Live Mode**: Research Demo **never deletes** the real article from live Supabase/SQLite or mutates live `multi_model_suite` counts—that is why live queue counts stay unchanged after a Research Demo run and only drop when you run **Live Mode Unlearning**. Live Mode (`execute_fast_live`) executes strictly the single selected/Auto-Best strategy without appending fake unexecuted comparison rows, and pre-flight suitability (`analyze_article_unlearning_suitability`) shows `Pending Run` / `Pre-Flight` rather than guessed post-run $L_2$ or MIA numbers.

---

## 10. 24-Hour Auto-Unlearn Policy & Bulk Multi-Select Operations

Live Mode now supports high-volume moderation safely without losing human oversight:

1. **Multi-Select Bulk Unlearning**:
   - Queue cards across Blocked, Half-Truth, Verified, and Reported/Future tabs include individual checkboxes plus a **`Select All`** toggle bar (`toggleSelectAllQueue`, `toggleQueueArticleSelection`) and **`Unlearn Checked`** (`executeCheckedBatchUnlearning`).
   - Backend `/api/v1/admin/unlearn-batch` enrolls targets consistently if needed, captures true `system_before` -> `system_after` snapshots, uses Block-Woodbury (`m > 1`) when batching algebraic removals, runs `_hard_delete_target_from_all_stores`, invalidates caches, and attaches batch `process_steps`.

2. **24-Hour Automatic Expiry for Unverified / Blocked Fake Claims (`TTL = 24h`)**:
   - `_compute_ttl_meta()` tracks `created_at` age on `BLOCKED` articles and renders a live countdown badge on every queue card:
     - Active timer: `Auto-Unlearn in Xh Ym`
     - Expired awaiting sweep: `TTL Expired — Queued for Purge`
     - Admin protected: `TTL Held (Manual Review Protected)`
   - **Zero-Schema Hold Override (`POST /api/v1/admin/news/{news_id}/hold-ttl`)**: Toggles `action_recommended="ADMIN_HELD_MANUAL_REVIEW"` (an existing `KNOWN_COLUMNS` field in `supabase_adapter.py`)—requiring **no** fragile Supabase DDL migration.
   - **Sweep Execution**: Runs periodically inside `background_news_sync_loop()` (when enabled) and on demand via `POST /api/v1/admin/auto-unlearn-expired?ttl_hours=24.0&dry_run=false` or the dashboard button.

---

## 11. Four-Pillar Empirical Verification & Merkle Cryptographic Receipts

Returned by `/api/v1/admin/evaluation-suite` (`build_four_pillar_evidence_suite` in [algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py)):

1. **Pillar 1 — Fake News Detection & Calibration Evidence**:
   - Macro-F1 & Weighted-F1, PR-AUC, ROC-AUC, Half-Truth Recall (Track J), Expected Calibration Error (ECE), Brier Score, per-pillar attribution (`s_content`, `s_context`, `s_knowledge`, `s_propagation`, `s_source`), and counterfactual minimal-edit shifts.
2. **Pillar 2 — Exact Unlearning Completeness Proofs**:
   - `Weight L2 Parity` ($||w_{\text{unlearned}} - w_{\text{gold\_retrain}}||_2 < 10^{-14}$ for Cholesky-524d / Block-Woodbury), empirical Membership Inference Attack (`MIA AUC ≈ 0.50`, meaning an attacker cannot distinguish forgotten vs. unseen test items), and Interactive Residual Memory Probe (`zero-trace-probe`).
3. **Pillar 3 — Pre- vs. Post-Unlearning Utility Parity**:
   - Retain Accuracy Before vs. After, Retain Utility Delta ($\approx 0.0000$), Precision/Recall/F1 retention on untouched test articles.
4. **Pillar 4 — Cryptographic & Cross-Track Audit Artifacts ([merkle_audit.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/merkle_audit.py))**:
   - Chained SHA-256 hash + Sparse Merkle exclusion receipt proving zero presence of the target sample ID across SQL/NoSQL, SISA partitions, Qdrant/pgvector, NetworkX KG, and cache layers.

---

## 12. `smritishuddhiAI` Operations Copilot & External API Integrations

**`smritishuddhiAI`** (`POST /api/v1/admin/copilot` in [main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py)) is the Admin operations assistant with real-time awareness of:
- Live database telemetry counts (`queue_summary`, `inspect_db`)
- Currently selected article or Research Demo sandbox ID (`selected_news_id`, `sandbox_id`)
- Optimal algorithm selection rationale (`recommend_model`)
- 24-hour TTL expiry countdown queue (`ttl_audit`)
- Staged non-enrolled `FUTURE_WATCH` claims (`future_claims`)
- 4-Pillar MIA / $L_2$ parity diagnostics (`analyze_mia`)
- Configured vs. missing API keys (`api_audit`)
- Direct single-click purge delegation (`unlearn_top`)
- Natural-language Q&A backed by `GeminiFactSynthesisClient` when `GEMINI_API_KEY` is configured (with zero-cost deterministic structured analysis locally when offline).

### External API Keys Summary (`.env.example` & `external_verifiers.py`)
Smriti Shuddhi already works offline/free out of the box (using embedded ML engines, static KB time-series, RSS feeds, and Open-Meteo weather). Adding these optional keys unlocks maximum real-time accuracy and `smritishuddhiAI` natural-language fluency:

| Env Variable | Provider & Cost | What It Powers |
| :--- | :--- | :--- |
| **`GEMINI_API_KEY`** | Google Gemini API (Free tier / Paid) | Powers Track U forensic XAI synthesis & `smritishuddhiAI` natural-language copilot reasoning (`gemini-flash-latest` / configured `GEMINI_MODEL`). **Highest priority addition.** |
| **`GOOGLE_FACTCHECK_API_KEY`** | Google Fact Check Tools API (Free) | Powers Track P international IFCN debunk claim search. |
| **`GUARDIAN_API_KEY`** | The Guardian Open Platform (Free developer key) | Corroborates international news claims against authoritative wire archives in Track Q. |
| **`GNEWS_API_KEY`** / **`THE_NEWS_API_TOKEN`** / **`NEWS_API_KEY`** | Live Global/Regional News APIs (Free tiers) | Expands real-time regional & multilingual wire corroboration in Track Q and Live Wire Sync. |
| **`SUPABASE_URL` & `SUPABASE_SERVICE_KEY`** | Supabase PostgreSQL ($0 Free Tier) | Persistent multi-instance storage for news, shards manifest, audit logs, and optional `pgvector`. |
| **`QDRANT_URL` / `REDIS_URL`** | Vector & Cache Tiers (Optional) | Distributed vector retrieval & cross-worker response cache; local in-process HNSW & `LocalMemoryCache` run free with $0 egress when unset. |

---

## 13. Cloud Deployment, Storage & Free-Tier Zero-Egress Hygiene

Smriti Shuddhi is specifically tuned in [.env.example](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/.env.example), [.github/workflows/deploy.yml](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/.github/workflows/deploy.yml), and [cloudflare/src/index.ts](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/cloudflare/src/index.ts) to operate comfortably on **free / low-cost tiers**:

1. **Zero-Idle / On-Demand Sync (Cloud Run + Supabase Egress Protection)**:
   - `ENABLE_BACKGROUND_SYNC=false` by default prevents idle background polling loops from waking Cloud Run containers (`--min-instances=0`, `--max-instances=1`, `--memory=2Gi`) or burning Supabase database egress overnight.
   - `SYNC_PGVECTOR_ON_BOOT=false` and `USE_PGVECTOR_REMOTE_QUERY=false` keep cold starts fast and avoid scanning remote Postgres vector tables per request—favoring local/in-memory HNSW (`524d`) plus cached queries.
   - In-process `LocalMemoryCache` + `_invalidate_api_caches` caches read endpoints cleanly while invalidating immediately on unlearn/learn mutations, preventing redundant Supabase reads across dashboard refreshes.
2. **Column Whitelisting (`KNOWN_COLUMNS` in `supabase_adapter.py`)**:
   - Writes only whitelisted columns across all 9 tables, ensuring features like `HOLD_24H_TTL` (`action_recommended`) never fail on strict PostgreSQL schemas.
3. **Cloudflare Edge Caching & Proxy (`cloudflare/src/index.ts`)**:
   - Serves the frontend on **Cloudflare Pages** (`smritishuddhi.pages.dev`) with `public, max-age=3600` on static CSS/JS assets (offloading static bandwidth from Cloud Run) and proxies `/api/*`, `/ws`, and `/static/uploads/*` dynamically to Cloud Run.
   - CI/CD skips redeploys on documentation-only commits (`paths-ignore: '**.md'`) so guide updates never waste build minutes.

---

## 14. File-by-File Codebase Reference Map

- [app/main.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py) — FastAPI entrypoint, Pydantic schemas, 21-track inference pipeline, enrollment/staging logic (`FUTURE_WATCH`, `HALF_TRUTH`), Live/Batch/Auto-TTL unlearning routes, Research Demo API, `smritishuddhiAI` copilot, telemetry & cache invalidation.
- [app/unlearning/algorithms.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) — `ALGORITHM_DISPLAY_NAMES`, `build_algorithm_process_steps`, `CholeskyExactStreamEngine` (`524d`), `DaRERandomForestEngine` (`140d`), `DecrementalClosedFormSVMEngine`, `ModularLoRADeactivationEngine`, `SISADataPartitioningEngine`, `BaselineFullRetrainEngine`, `MultiModelUnlearningSuite`, `ResearchDemoSandboxManager`, and 4-Pillar empirical suite.
- [app/unlearning/engine.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/engine.py) — Physical 6-step SISA shard CSV purge and PyTorch LoRA checkpoint update/manifest persistence.
- [app/unlearning/merkle_audit.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/merkle_audit.py) — Sparse Merkle Tree exclusion receipts and hash chain audit trail.
- [app/models/lora_sisa.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/lora_sisa.py) — `FrozenDebertaBackbone`, Rank-8 SISA LoRA training/inference (`s3t_micro_slices`, `sift_merged_prob`).
- [app/models/fusion.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/fusion.py) — 5-Pillar log-odds Bayesian MoE Fusion, `FUTURE_FORECAST_WATCH` routing, uncertainty calibration & counterfactual explainer.
- [app/retrieval/encoder.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/encoder.py) — `IndicPhoneticCanonicalizer`, per-script Z-score stats, `encode_unified_524d` (`384d + 128d + 12d`).
- [app/retrieval/knowledge_base.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/knowledge_base.py) — Quantitative time-series checks (`lakh`/`crore` normalization & `FUTURE_COMMODITY_PROJECTION`), `ZeroKnowledgeDisambiguator`, `MultimodalForensicsEngine`, propagation & internal evidence helpers.
- [app/retrieval/external_verifiers.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/external_verifiers.py) — `GeminiFactSynthesisClient`, Open-Meteo weather, Google Fact Check API, Guardian/News corroboration clients.
- [app/retrieval/vector_store.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/vector_store.py) & [app/retrieval/graph_store.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/retrieval/graph_store.py) — Qdrant/pgvector semantic retrieval & NetworkX/Neo4j chronological knowledge graph.
- [app/db/supabase_adapter.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/db/supabase_adapter.py) & [app/db/sqlite_adapter.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/db/sqlite_adapter.py) — Dual persistence adapters with whitelisted column enforcement.
- [app/cache/redis_controller.py](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/cache/redis_controller.py) — Redis / local zero-cost fallback cache controller.
- [templates/enterprise_dashboard.html](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/templates/enterprise_dashboard.html), [static/dashboard.css](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/static/dashboard.css), [static/dashboard.js](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/static/dashboard.js) — Multi-theme broadsheet newspaper frontend, Reporter Front Page vs. Admin Workbench separation, Process Trace Visualizers, 24h TTL UI, Multi-Select Bulk Unlearn, Research 6-Clone Lab, and `smritishuddhiAI` panel.
- [cloudflare/src/index.ts](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/cloudflare/src/index.ts) & [cloudflare/wrangler.jsonc](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/cloudflare/wrangler.jsonc) — Cloudflare Worker edge proxy + asset caching rules.
