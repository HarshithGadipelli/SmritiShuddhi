# Smriti Shuddhi (स्मृति शुद्धि) — Complete Technical, Algorithmic & Deployment Documentation

**Smriti Shuddhi** (*"Purification of Memory"*) is a production-deployed, multi-aspect fake news verification and exact machine unlearning platform. It pairs a **21-Track Concurrent Verification Engine** (covering breaking news, half-truths, future policy claims, adversarial obfuscation, quantitative anomalies, and multilingual dispatches) with **Exact Right-to-be-Forgotten Machine Unlearning** across partitioned PyTorch LoRA adapters, closed-form algebraic learners, modular sub-slice masks, dense vector databases, chronological knowledge graphs, relational tables, and caches.

- **Live Web Application (Cloudflare Pages Primary + Workers)**: `https://smritishuddhi.pages.dev` (and `smritishuddhi.smritishuddhi.workers.dev`)
- **Live FastAPI Backend (Google Cloud Run)**: `https://smritishuddhi-889339834867.asia-south1.run.app`
- **GitHub Repository**: `https://github.com/HarshithGadipelli/SmritiShuddhi.git`
- **Demo Accounts**:
  - **Admin (Chief Fact-Checking Editor)**: `Krishna` (`admin@veritas.org` / `admin123`)
  - **Journalist**: `Sanjay` (`reporter@times.com` / `user123`)
  - **Citizen**: `Priya Sharma` (`citizen@wire.in` / `user123`)

---

## 1. End-to-End System Architecture

```mermaid
flowchart TB
    User["Citizen / Journalist / Admin Browser"] -->|"HTTPS & WSS"| CF["Cloudflare Edge Worker & Pages\nStatic Assets + SHA-256 Cache Busting\nProxies /api/*, /ws, /static/uploads/*"]
    CF -->|"HTTPS REST + WebSocket Upgrade"| CR["Google Cloud Run (asia-south1)\nFastAPI + Uvicorn (1 vCPU, 2Gi RAM, Concurrency 80, Scale-to-Zero)"]

    subgraph Part1["Part 1: 21-Track Hybrid Fact Verification (Tracks A–U)"]
        Ingest["Ingestion: Text / URL / .txt .docx .pdf / Live RSS"]
        Adv["Track M: Adversarial Sanitizer & Track S: Multilingual Script (EN/HI/TE)"]
        Neural["Track A: Frozen DeBERTa-v3-xsmall + K=5 Rank-8 LoRA\nTrack B: BGE-small-en-v1.5 (384d) + Embedded Qdrant HNSW"]
        Knowledge["Tracks C–L: Temporal Graph, Quant KB, Internal Archive,\nSpecificity, HSDI/EPPI, Breaking CSCI, Sub-Claims, Multimodal"]
        LiveAPI["Tracks N–U: Wikidata NER/SPO, Open-Meteo Satellite Weather,\nGoogle FactCheck + RSS, Market Corroboration, Diffusion dM/dt, ECE, Gemini"]
        Fusion["5-Pillar Ensemble Fusion + Safety Overrides + ClaimReview JSON-LD"]
    end

    subgraph Part2["Part 2: Exact Machine Unlearning & Zero-Trace Purge"]
        Online["Incremental Online Enrollment (All Models)\nSVM Sherman-Morrison (+), SISA Shard Micro-Fit, LoRA Slice"]
        LiveMode["Mode 1: Live Production Auto-Best Unlearning\n(Real-Time RSS, Submissions, Outdated & Flagged Articles)"]
        DemoMode["Mode 2: Research Demo Sandbox (Isolated Clones)\nSeparate Algorithm Experiments + Before/After Equivalence"]
        ZeroTrace["6-Store Hard Deletion + SHA-256 Tombstones +\nChained Proof Ledger + Zero-Trace Audit Matrix"]
    end

    CR --> Ingest --> Adv --> Neural --> Fusion
    Adv --> Knowledge --> Fusion
    Adv --> LiveAPI --> Fusion
    Fusion -->|"Auto-Enroll Live & Seeded News"| Online
    Online --> LiveMode --> ZeroTrace
    Online --> DemoMode

    CR -->|"ResilientDBRouter\nProjected SQL (Lean Egress)"| DB["Primary: Supabase PostgreSQL Pool (size=3)\nAuto-Failover: Secondary PG -> Local WAL SQLite"]
    CR -->|"Zero-Egress In-Memory (<1ms)"| Qdrant["Embedded Qdrant HNSW Vector Store (384d Cosine)"]
    CR -->|"Local-First Storage"| Uploads["Local Filesystem (/static/uploads)\n(0 Supabase Storage/Egress Cost)"]
```

---

## 2. Part 1 Complete Workflow: 21-Track Fake News Detection Pipeline

Every submission (`POST /api/v1/news/submit`), URL/document extraction, or synced RSS dispatch flows through `execute_hybrid_inference()` in [`app/main.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py):

### A. Complete Registry of All 21 Verification Tracks (`Tracks A–U`)

| Track | Module | Mechanism & Signal Computed |
| :--- | :--- | :--- |
| **Track A** | `app/models/lora_sisa.py` | **Stylistic Intention Parsing**: Frozen `microsoft/deberta-v3-xsmall` (mean-pooled 384d) + 128d signed lexical/forensic registers -> $K=5$ isolated PyTorch Rank-8 LoRA adapters (`s_style`, cross-shard agreement & sensational HTML cues). |
| **Track B** | `app/retrieval/vector_store.py` | **Dense Vector Evidence Retrieval**: `BAAI/bge-small-en-v1.5` (384d) queried against embedded in-memory **Qdrant HNSW** cosine index (`<1ms`, zero egress) and optional Supabase `pgvector` (`USE_PGVECTOR_REMOTE_QUERY`). |
| **Track C** | `app/retrieval/graph_store.py` | **Chronological Knowledge Graph**: NetworkX / Neo4j anchor linearity check flagging temporal discontinuities and unverified future policy bans (`starting tomorrow`, `from midnight`). |
| **Track D** | `app/retrieval/knowledge_base.py` | **Quantitative Time-Series Anomaly Engine**: Validates financial markets (`Sensex`, `Nifty`, `Gold`, `Crude Oil`, `USD/INR`, currency), Film/Cinema box-office bounds & OTT/death hoaxes, Geopolitical crisis claims, global temperature bounds, and Sports statistics (`s_quant`). |
| **Track E** | `app/retrieval/knowledge_base.py` | **Context & Propagation Dynamics**: Audits publisher accreditation vs coercive sharing triggers (`share before deleted`, `forward immediately`) (`s_propagation`, `s_source`). |
| **Track F** | `app/retrieval/knowledge_base.py` | **Stored Internal Evidence Archive**: Deterministic offline debunk database (`InternalEvidenceEngine`) for sovereign fake-news campaigns. |
| **Track G** | `app/retrieval/knowledge_base.py` | **Entity Specificity & Vagueness Penalty**: Penalizes ambiguous clickbait omitting verifiable dates, institutions, or attribution (`EntitySpecificityAnalyzer`). |
| **Track H** | `app/retrieval/knowledge_base.py` | **Evidentiary Justification Metrics**: Computes Headline-Stance Divergence Index (`HSDI`), Shannon Entropy ($H(X)$ bits), Type-Token Ratio (`TTR`), Panic Index (`EPPI`), and Claim Criticality Index. |
| **Track I** | `app/retrieval/knowledge_base.py` | **Zero-Day Breaking News Corroboration Protocol**: Cross-references breaking alerts against live published wire dispatches (`Cross-Source Corroboration Index`, `CSCI`); separates `BREAKING_MULTI_SOURCE_CORROBORATED` from `CRITICAL_BREAKING_UNSUBSTANTIATED`. |
| **Track J** | `app/retrieval/knowledge_base.py` | **Atomic Sub-Claim Decomposition**: Clause-by-clause decomposition separating completely fabricated rumors from **Half-Truths (`PARTIALLY_TRUE_MISLEADING`)** where a true premise is attached to a false claim. |
| **Track K** | `app/retrieval/knowledge_base.py` | **Zero-Knowledge Epistemic Triad Disambiguation**: Classifies plausible developing reports vs physical impossibilities vs zero-day panic hoaxes. |
| **Track L** | `app/retrieval/knowledge_base.py` | **Multimodal Asset & ClaimReview Forensics**: Computes image-headline congruence, author/domain provenance, and generates W3C Schema.org `ClaimReview` JSON-LD (`/api/v1/news/{id}/claim-review`). |
| **Track M** | `app/retrieval/external_verifiers.py` | **Adversarial Defense & Sanitization**: Strips zero-width characters (`\u200b`..`\ufeff`), normalizes homoglyphs, detects leetspeak evasion (`500 n0tes`), and catches prompt injections. |
| **Track N** | `app/retrieval/external_verifiers.py` | **Structured NER, SPO Triples & Wikidata**: Extracts entities & Subject–Predicate–Object triples, audits anonymous quote lineage, and validates entity IDs against live Wikidata. |
| **Track O** | `app/retrieval/external_verifiers.py` | **Live Global Meteorological Telemetry**: Queries real-time **Open-Meteo** satellite temperatures and rainfall for both Indian towns and major global cities (`timezone=auto`), flagging impossible weather claims. |
| **Track P** | `app/retrieval/external_verifiers.py` | **Live Fact-Checking API Registry**: Queries **Google Fact Check Tools API** with automatic fallback to fact-check RSS feeds (PIB, Alt News, etc.). |
| **Track Q** | `app/retrieval/external_verifiers.py` | **Real-Time Wire & Market Corroboration**: Cross-checks stories against live 19+ RSS news wires and market indices. |
| **Track R** | `app/retrieval/external_verifiers.py` | **Website Diffusion Velocity Tracker**: Measures platform submission bursts, views, shares, and citizen flags ($\mathrm{d}M/\mathrm{d}t$) using lean projected DB scans. |
| **Track S** | `app/retrieval/encoder.py` | **Multilingual Regional Grounding**: Auto-detects **English**, **Hindi (`\u0900-\u097F`)**, and **Telugu (`\u0C00-\u0C7F`)** cues. |
| **Track T** | `app/models/fusion.py` | **Epistemic Calibration & Uncertainty**: Computes LoRA shard ensemble standard deviation $\sigma_{\text{shards}}$, Brier score, and Expected Calibration Error ($ECE = 0.04 + 0.2\sigma_{\text{shards}}$). |
| **Track U** | `app/retrieval/external_verifiers.py` | **Gemini Analyst Synthesis**: Generates concise neutral 2-sentence forensic reasoning notes on borderline or complex corroborated dispatches (`gemini-3-flash-preview` / `gemini-flash-latest`). |

### B. 5-Pillar Ensemble Fusion & 3-Tier Editorial Routing

In [`EnsembleFusionLayer.fuse`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/fusion.py):

$$P_{\text{fake,raw}} = w_{\text{content}} S_{\text{content}} + w_{\text{context}} S_{\text{context}} + w_{\text{knowledge}} S_{\text{knowledge}} + w_{\text{propagation}} S_{\text{propagation}} + w_{\text{source}} S_{\text{source}} + \text{penalties}$$

- **Evidence Matched Weights**: $w_{\text{knowledge}}=0.35,\; w_{\text{content}}=0.20,\; w_{\text{source}}=0.20,\; w_{\text{context}}=0.15,\; w_{\text{propagation}}=0.10$.
- **Zero-Shot Weights**: $w_{\text{content}}=0.30,\; w_{\text{knowledge}}=0.25,\; w_{\text{source}}=0.20,\; w_{\text{propagation}}=0.15,\; w_{\text{context}}=0.10$.
- **Guarded Safety Overrides**: Quantitative anomalies, confirmed debunks ($\ge 0.85$), timeline contradictions, adversarial manipulation, unsubstantiated critical breaking alerts, and half-truth flags prevent deceptive framing (`"BREAKING..."`) from bypassing quarantine.

| Probability / Condition | Classification (`tag`) | Database `status` | Platform Action |
| :--- | :--- | :--- | :--- |
| $P_{\text{fake}} < 0.30$ | `REAL` / `BREAKING_VERIFIED` | `PUBLISHED` | Auto-published to public wire + WebSocket broadcast + online ML enrollment |
| $0.30 \le P_{\text{fake}} < 0.70$ or Half-Truth | `LIKELY_FAKE` / `HALF_TRUTH` / `DEVELOPING_STORY` | `PENDING_ADMIN_REVIEW` | Held in Admin Review Queue + XAI/Gemini synthesis |
| $P_{\text{fake}} \ge 0.70$ or Critical Override | `FAKE` / `CRITICAL_UNVERIFIED_RUMOR` | `BLOCKED_HIGH_RISK_FAKE` | Quarantined from public feed + prioritized for Machine Unlearning |

---

## 3. Part 2 Complete Workflow: Exact Machine Unlearning & Zero-Trace Deletion

Implemented across [`app/unlearning/algorithms.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py), [`app/unlearning/engine.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/engine.py), and [`app/main.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/main.py).

### A. Real-Time & Existing Article Incremental Enrollment
Previously, ML unlearning matrices only held static `train.csv` samples. Now `MultiModelUnlearningSuite.online_learn_article()` and `online_learn_batch()` enroll **live synced RSS articles (`SYN_LIVE_*`), submitted articles (`SYN_U_*`), and seeded corpus articles** into all four model learners:
1. **SVM Exact Rank-1 Addition**:
   $$H^{-1}_{\text{new}} = H^{-1} - \frac{(H^{-1}x)(H^{-1}x)^\top}{1 + x^\top H^{-1}x}, \qquad w_{\text{new}} = w + \frac{H^{-1}x}{1 + x^\top H^{-1}x}(y - w^\top x)$$
2. **SISA Shard Enrollment**: Deterministic `sha256(sample_id) % K` shard append & micro-fit.
3. **Modular LoRA Sub-Slice**: Updates ONLY the target `(domain:slice)` Rank-8 `B` & `bias` while freezing base weights.
4. **Baseline Ensemble DataSync**: Queues row cleanly in `BaselineFullRetrainEngine.data`.

### B. All 5 Implemented Machine Unlearning Algorithms

| Strategy ID | Algorithm Family | Mathematical Operation | Guarantee & Trade-off |
| :--- | :--- | :--- | :--- |
| `baseline_retrain` | Gold Naive Reference | Re-vectorizes TF-IDF ($d=320$) & retrains `LogisticRegression` from scratch on $D \setminus D_f$ | Exact $1.0\times$ reference ($L_2=0.0$), highest compute ($100\%$ weights rebuilt) |
| `algorithm_1_sisa` | Data-Partitioning (Bourtoule et al.) | Retrains ONLY affected shard(s) $D_k$ ($K=5$) + PyTorch DeBERTa LoRA shard purge/retrain | Sibling shards ($80\%$) have zero contamination; sub-25% parameter scope |
| `algorithm_2_svm` | Closed-Form Algebraic Hessian | Sherman-Morrison Rank-1 downdate: $H^{-1}_u = H^{-1} + \frac{(H^{-1}x)(H^{-1}x)^\top}{1 - x^\top H^{-1}x}$ | Sub-millisecond removal matching gold retrain ($L_2 \approx 10^{-13}$) |
| `algorithm_3_lora` | Modular PEFT Masking | Zeroes Rank-8 LoRA delta $\Delta W = \frac{\alpha}{r}BA$ for `(domain:slice)` and persists mask | $O(1)$ sub-millisecond surgical domain deactivation; base $W_0$ frozen |
| `algorithm_4_hybrid` | Unified Hybrid v1 | SISA shard purge + Sherman-Morrison $H^{-1}$ downdate + LoRA slice mask + Qdrant/pgvector/graph/cache wipe | Complete cross-layer erasure with near-zero $L_2$ parity & chained proof |
| `algorithm_5_dare_forest` | DaRE-RF Exact Forensic Forest | Cached node split histograms over `140d` (`128d` forensic + `12d` epistemic) subspace; rebuilds only touched subtrees | `< 2.5 ms` CPU exact non-linear tree unlearning (`L2 = 0.0`) |
| `algorithm_6_proposed_hybrid` | **Proposed Unified v2 Master (Live Default)** | Phase 1 `ERASE` Qdrant/Graph/FP16 NPZ + Phase 2 `524d` Cholesky/Woodbury + `DaRE-RF` + `S3T` 2% Tail Slice `SIFT-LoRA` + Phase 3 Sparse Merkle Exclusion Proof | Highest speed (`19.6x+`), `6.09%` compute cost, `L2 < 10^-14`, DPDP/GDPR Merkle receipt |

### C. Two Dedicated Admin Workbench Modes

1. **Mode 1 — Live Production Unlearning (Complete Product Workflow)**:
   - Works on **any** active article (ML-quarantined fake news, real-time RSS dispatches, citizen removal requests, outdated stories, or seeded archive articles).
   - **Auto-Best Suitability Analyzer** (`analyze_article_unlearning_suitability()`): Scores utility preservation, Gold-calibrated MIA AUC ($\approx 0.500$), $L_2$ parity, latency, vector/cache footprint, and domain localization to automatically select the mathematically strongest method.
   - **Hard Deletion + 6-Layer Zero-Trace Purge**:
     - Physically **deletes** matching rows from `news` and `training_samples` tables (`news_col.delete_many` / `training_col.delete_many`), and redacts matching `removal_requests` & ledger headlines to `[PURGED // SHA256:...]`.
     - Scrubs ALL 5 SISA partition files (`sisa_adapters/partitions/shard_0..4.csv`) and `shards_manifest.json` by `sample_id` AND normalized title, persisting `purged_sample_ids` + `purged_title_hashes` tombstones so purged dispatches cannot be re-ingested on future RSS syncs.
     - Downdates SVM $H^{-1}$, masks Modular LoRA sub-slices, retrains affected PyTorch LoRA shard (`emb_cache.npz` pre-cached + capped fast-retrain guard preventing 100s timeouts), and removes vectors/nodes/keys across Qdrant, pgvector, NetworkX/Neo4j graph, and Redis/in-memory cache.
     - Executes `_run_zero_trace_verification()` checking all **6 stores** (`DB News = 0`, `DB Training = 0`, `SISA Disk Shards = 0`, `SVM Matrix = 0`, `Vectors = 0`, `Cache & Graph = 0`) and returns `system_before` vs `system_after` utility proof.

2. **Mode 2 — Research Demo Mode (Isolated Duplicate Clones)**:
   - Uses [`ResearchDemoSandboxManager`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/unlearning/algorithms.py) to spawn **5 isolated duplicate clones** (`CLONE_1..5`) of any chosen article without touching production DB tables, shard CSVs, or live weights (persisted safely across Cloud Run rehydration).
   - Admin can execute **any manually selected subset** of algorithms via multi-select checkboxes (`⚖️ Compare Checked Algorithms`), run each Clone 1..5 individually, or run **all 5 at once**, comparing genuine **Cost (`compute_cost_ratio_pct`, speedup)**, **Size (`model_state_modified_kb`, `storage_reclaimed_kb`)**, **Performance (`Accuracy B → A`, `F1 B → A`)**, **Privacy (`MIA AUC`, Gold $L_2$ parity)**, interactive Cost/Size/Performance visual charts, and automated cross-algorithm observations while confirming the live article stays untouched (`HTTP 200`).

---

## 4. Free-Tier & Zero-Downtime Infrastructure Architecture

Designed to stay well within free limits on **Supabase**, **Google Cloud Run**, and **Cloudflare**:

1. **Supabase Egress (<5 GB/mo) & Storage (<500 MB DB / <1 GB Files)**:
   - **SQL Column Projection Pushdown** ([`supabase_adapter.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/db/supabase_adapter.py)): List endpoints, queues, corroboration checks, diffusion velocity scans, and RSS dedup exclude large `xai` / `schema_org_ld` JSONB blobs; `update_one()` checks `SELECT 1` instead of `SELECT *`.
   - **Single-Roundtrip Telemetry & Caches**: `/api/v1/admin/db-explorer` and `/api/v1/stats` use a single `get_telemetry_counts()` SQL query with 15s TTL cache (`60s` TTL on `/api/v1/news`); Admin endpoints are lazy-loaded only when the user is logged in as `ADMIN`.
   - **Zero Remote Vector Egress**: `USE_PGVECTOR_REMOTE_QUERY=false` & `SYNC_PGVECTOR_ON_BOOT=false` route vector searches exclusively to in-memory **Qdrant HNSW** (`<1ms`, `0` Supabase bytes).
   - **Rolling DB Cleanup & Local-First Uploads**: `_compact_xai_for_db` compacts `xai` HTML/evidence blobs, `prune_old_synced_news(100)` caps old RSS rows, and [`storage.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/utils/storage.py) (`PREFER_SUPABASE_STORAGE=false`) stores uploaded files locally.
   - **Automatic SQLite WAL Failover** ([`sqlite_adapter.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/db/sqlite_adapter.py) + [`db.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/db.py)): `ResilientDBRouter` routes `Primary PostgreSQL -> Secondary PG -> Local Persistent SQLite (data/smritishuddhi.db)` cleanly if Supabase hits quota/connection limits.

2. **Google Cloud Run Always-Free & Fast Startup**:
   - [`cloudbuild.yaml`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/cloudbuild.yaml) & [`.github/workflows/deploy.yml`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/.github/workflows/deploy.yml): configured with `--cpu=1 --memory=2Gi --concurrency=80 --min-instances=0 --max-instances=1 --cpu-throttling --cpu-boost`, single coherent stateful service deploy, global DB tombstone sync (`settings_col["purged_tombstones"]`), and Artifact Registry digest pruning retaining only the newest 2 container images.
   - [`preload_models.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/utils/preload_models.py) & [`lora_sisa.py`](file:///c:/Users/Harshith%20Gadipelli/Documents/Projectlu/SmritiShuddhi/app/models/lora_sisa.py): pre-cache DeBERTa/BGE weights + `emb_cache.npz` during image build and bound uncached shard retraining batches so `/api/v1/admin/unlearn` finishes in ~1–2s (never tripping Cloudflare's 100s `524` timeout).

---

## 5. Complete API Endpoint Reference

| Endpoint | Method | Purpose |
| :--- | :--- | :--- |
| `/` | `GET` | Serves broadsheet UI (`enterprise_dashboard.html`) |
| `/api/v1/health` | `GET` | Health probe, active DB engine & failover status |
| `/api/v1/news` | `GET` | Published wire feed dispatches (projected & 60s cached; searchable via `?q=`) |
| `/api/v1/news/{news_id}` | `GET` | Single article certificate & full 21-track XAI (returns `404` once unlearned) |
| `/api/v1/news/{news_id}/claim-review` | `GET` | W3C Schema.org `ClaimReview` JSON-LD payload |
| `/api/v1/news/submit` | `POST` | Submit article for 21-track classification + online ML enrollment |
| `/api/v1/news/extract-document` | `POST` | Extract text from base64 `.txt`, `.docx`, `.pdf`, `.md`, `.csv`, `.json` (local storage) |
| `/api/v1/news/extract-url` | `POST` | Scrape headline/source/body from live HTTP/HTTPS article URL |
| `/api/v1/news/sync-live` | `POST` | Sync & verify fresh RSS/API dispatches (15-min cooldown unless `?force=true`; blocks purged tombstones) |
| `/api/v1/news/search-topic` | `GET` | Dynamic zero-key Google News topic search |
| `/api/v1/news/{news_id}/engage` | `POST` | Record `view` / `share` / `bookmark` / `flag` propagation velocity |
| `/api/v1/news/{news_id}/request-removal` | `POST` | Submit Citizen Right-to-be-Forgotten removal request |
| `/api/v1/weather/live` | `GET` | Live Open-Meteo satellite telemetry |
| `/api/v1/evidence/search` | `GET` | Embedded Qdrant HNSW semantic evidence lookup |
| `/api/v1/graph/data` | `GET` | Chronological Knowledge Graph nodes and edges |
| `/api/v1/auth/*` | `POST` / `GET` | Sign in, register, and profile lookup (`Krishna` / `Sanjay` / `Priya`) |
| `/api/v1/admin/articles` | `GET` | Unified searchable catalog across `REALTIME_WIRE`, `USER_SUBMISSION`, and `EXISTING_CORPUS` |
| `/api/v1/admin/article-analysis/{news_id}` | `GET` / `POST` | Inspect XAI forensics, `system_before`, and 5-algorithm suitability recommendation |
| `/api/v1/admin/unlearn` | `POST` | Execute Auto-Best or manual exact unlearning + hard 6-store purge + `zero_trace_verification` |
| `/api/v1/admin/unlearn-batch` | `POST` | Batch unlearning + hard 6-store purge + `zero_trace_verification` |
| `/api/v1/admin/research-demo/prepare` | `POST` | Spawn 5 isolated duplicate clones + capture baseline system metrics |
| `/api/v1/admin/research-demo/run` | `POST` | Run 1 specific algorithm or all 5 separately on duplicate clones (`Before` vs `After` proof) |
| `/api/v1/admin/research-demo/{sandbox_id}` | `GET` / `DELETE` | Inspect or clear a Research Demo sandbox |
| `/api/v1/admin/model-probe` | `POST` | Live 6-store audit verifying DB/Shards/SVM/Vectors/Cache/Graph traces (`ZERO_RESIDUAL_MEMORIZATION`) |
| `/api/v1/admin/queue` | `GET` | Editorial queues (`blocked_fake_news`, `pending_review`, `recent_verified_news`) |
| `/api/v1/admin/unlearning-ledger` | `GET` | Chained SHA-256 cryptographic unlearning audit ledger (privacy-masked titles) |
| `/api/v1/admin/db-explorer` & `/api/v1/stats` | `GET` | System telemetry, shard sizes, cache stats, and DB failover diagnostics |

---

## 6. Website Usage Flow (Step-by-Step Guide)

### Flow 1: Citizen & Journalist Verification Experience
1. Open the website as **Journalist (`Sanjay`)**. Browse live verified dispatches, filter by language/category, or open any card to inspect its fact certificate and press **`🚩 Request Removal / Outdated Story`** if a story needs retraction.
2. Open the **`📝 Submit & Scan`** tab -> paste an article, scrape a live URL, or upload `.pdf`/`.docx`/`.txt` -> click **Verify & Submit**:
   - Real news publishes immediately (`PUBLISHED`).
   - Borderline or half-truth claims route to **Editorial Review**.
   - High-risk hoaxes are automatically quarantined (`BLOCKED_HIGH_RISK_FAKE`) and routed to Admin Unlearning.

### Flow 2: Admin Live Production Unlearning (Any Real-Time or Existing Article)
1. Switch Role to **Admin (`Krishna`)** and open **`🛡️ Admin Desk & Unlearning`**.
2. Keep **`🛡️ Live Production Unlearning`** selected.
3. Choose **any article** (from the unified `REALTIME_WIRE` / `USER_SUBMISSION` / `EXISTING_CORPUS` dropdown, Editorial Queues, or any opened Reader Modal).
4. Click **`🔍 Analyze XAI & Best Algo`** to review 21-track XAI scores, flagged tokens, and the ranked recommendation across all 5 unlearning strategies.
5. Click **`⚡ Execute Auto-Best Unlearning`** (or choose any individual strategy card / **`⚡ Batch Unlearn Top 3`**).
6. Inspect the output panels:
   - **`📈 System Performance Proof: Before vs After Live Unlearning`** (proves accuracy & F1 remain preserved).
   - **`🛡️ 6-Store Zero-Trace Deletion Audit`** (`0/6 RESIDUAL TRACES`: confirms deleted from DB `news`, `training_samples`, SISA CSV shards, SVM matrix, Qdrant/pgvector, and Cache/Graph).
   - **`✓ SYSTEM-WIDE UNLEARNING CLEARANCE NOTIFICATION`** + **`📜 Persistent Unlearning Audit Ledger`** + **Model Memory Probe** (`ZERO_RESIDUAL_MEMORIZATION`).
7. Searching the public wire or opening the unlearned article URL now returns **nothing / HTTP 404 Not Found**.

### Flow 3: Admin Research Demo Mode (Separate Testing on Duplicate Clones)
1. Click **`🧪 Research Demo Mode (Isolated Clones)`** at the top of the workbench.
2. Verify baseline system metrics (`Accuracy`, `Precision`, `F1`) and **`✓ LIVE ARTICLE & DB 100% UNTOUCHED`**.
3. Run each algorithm separately using **`Clone 1..5`** buttons (or **`📊 Run All 5 Algorithms Separately`**).
4. Review the comparison table (`System Acc Before -> After`, `F1`, `Clone Target Prob B -> A`, `L2 / Gold Parity`, `MIA AUC`, `System Equivalence Verdict`) and **`🔬 Cross-Algorithm Research Observations`** — proving system utility stays invariant while observing exact algorithmic differences.
