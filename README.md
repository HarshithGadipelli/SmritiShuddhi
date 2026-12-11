---
title: Smriti Shuddhi
emoji: 🛡️
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 8080
pinned: false
---

# Smriti Shuddhi (स्मृति शुद्धि) — AI Fact Verification & Exact Machine Unlearning

**Smriti Shuddhi** is a full-stack real-time news verification and **Right-to-be-Forgotten machine unlearning** platform:

- **Live Deployed Web Portal (Cloudflare Edge + Assets)**: `https://smritishuddhi.smritishuddhi.workers.dev`
- **Live FastAPI Backend (Google Cloud Run)**: `https://smriti-shuddhi-app-889339834867.asia-south1.run.app`
- **Full Technical, Algorithmic, API & Git Deployment Guide**: Read **[DOCUMENTATION.md](DOCUMENTATION.md)** for complete point-to-point documentation.

---

## Core Capabilities

- **Part 1 — Multi-Aspect 21-Track Verification (Including Breaking & Future Claims)**:
  - **Tracks A–U + Bayesian MoE Fusion**: Frozen `deberta-v3-xsmall` + S3T Rank-8 LoRA adapters ($K=5 \times S=10$) + `Cholesky-524d` / `DaRE-RF 140d` + `MultilingualRegionalEncoder` (`BAAI/bge` + `IndicPhoneticCanonicalizer`) + Qdrant HNSW (ERASE quantized buckets) + optional Supabase `pgvector`.
  - **Adversarial & Deep Forensic Layer**: Track M zero-width/homoglyph/leetspeak & Indic phonetic sanitizer, Track D quantitative baseline bounds + future commodity deferral (`FUTURE_WATCH`), Track I MinHash/Jaccard (`>0.82`) Syndication De-Duplicator (`CSCI`), Track C NetworkX interval graph + Canonical Event Hash (`RECYCLED_ARCHIVE_HIJACK`), Track J atomic sub-claim half-truth decomposition, Track L multimodal forensics (`ELA`/`pHash`/EXIF/OCR/AV/Docs), Schema.org `ClaimReview` JSON-LD, and honest `evaluation_tracks_detail` status logging (`EXECUTED_*` vs `SKIPPED_*`).
  - **Real-Time Grounding & Continuous Learning**: The Guardian, 19 multilingual RSS feeds, Google Fact Check Tools API (+ RSS fallback), Open-Meteo telemetry, Wikidata NER/SPO, and Gemini synthesis—paired with confidence-gated live learning (`Cholesky cholupdate`, `DaRE-RF`, `S3T`, NetworkX Graph, Qdrant).
- **Part 2 — 6-Strategy Exact Machine Unlearning & 6-Clone Research Sandbox**:
  - Distinct non-duplicate unlearning suite: `baseline_retrain` (Gold reference), `algorithm_1_sisa` (`S3T K=5×S=10` micro-slice isolation), `algorithm_2_svm` (`524d` Cholesky Rank-1 `cholupdate` / Block-Woodbury `P_u`), `algorithm_3_lora` (`SIFT-Mask` Rank-8 LoRA), `algorithm_5_dare_forest` (`140d DaRE-RF`), and canonical **`algorithm_4_hybrid` (`Unified Master Hybrid`)** (with backward-compatible alias support for `algorithm_6_proposed_hybrid`).
  - **Two Distinct Modes & Cryptographic Verification**: **Live Mode** executes only the selected/Auto-Best strategy cleanly with authentic empirical metrics (zero fake comparison rows) and triggers full 8-store purge (`DB`, `training_samples`, SISA CSVs, Cholesky/SVM matrices, Qdrant/pgvector, NetworkX KG, 524d/140d/`pHash` features, Redis/memory cache, propagation logs), Sparse Merkle exclusion receipts, and `ZERO_RESIDUAL_MEMORIZATION` model probing. **Research Demo Mode** spawns 6 isolated deep-copy clones on one target article for side-by-side comparison without touching live weights or production queues.

## Quick Start (Git Clone & Run Locally)

```powershell
git clone https://github.com/HarshithGadipelli/SmritiShuddhi.git
cd SmritiShuddhi
.\scripts\start_project.ps1
```

Or step-by-step:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env with your Supabase Session Pooler URI (port 5432) and optional API keys
python scripts\generate_demo_dataset.py --rows 1200
python training\train_sisa.py --data data\processed\train.csv
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

See **[DOCUMENTATION.md](DOCUMENTATION.md)** for full mathematical formulations, all 41 API routes, Supabase SQL setup, Cloudflare Workers sync, and GitHub Actions auto-deploy CI/CD instructions.
