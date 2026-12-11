"""
Automated Exactness, Zero-Ghost-Recall, Cryptographic Merkle & Routing Tests
for Smriti Shuddhi's Upgraded 21-Track & Exact Machine Unlearning Architecture.
"""

import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.retrieval.encoder import regional_encoder, IndicPhoneticCanonicalizer
from app.retrieval.vector_store import vector_store
from app.retrieval.graph_store import graph_engine
from app.unlearning.algorithms import CholeskyExactStreamEngine, DaRERandomForestEngine, multi_model_suite
from app.unlearning.engine import unlearning_engine
from app.unlearning.merkle_audit import SparseMerkleAuditLedger
from app.main import execute_hybrid_inference


def test_unified_524d_tensor_and_indic_phonetic():
    canon = IndicPhoneticCanonicalizer.canonicalize("Sarkaar jhooth khabr yojna aadhar")
    assert "sarkar" in canon and "yojana" in canon and "aadhaar" in canon
    vec = regional_encoder.encode_unified_524d(
        "ISRO Lunar Mission Update",
        "Indian Space Research Organisation confirmed orbital calibration in Bengaluru.",
    )
    assert vec.shape == (524,), f"Expected 524d, got {vec.shape}"
    assert np.isfinite(vec).all()


def test_single_and_batch_cholesky_woodbury_exactness():
    rng = np.random.default_rng(42)
    n_samples, dim = 160, 524
    X = rng.normal(0.0, 0.15, size=(n_samples, dim)).astype(np.float64)
    y = (rng.random(n_samples) > 0.5).astype(np.int32)
    sids = [f"TEST_SID_{i}" for i in range(n_samples)]

    eng = CholeskyExactStreamEngine(dim=dim, l2_reg=1.0)
    eng.fit_matrix(X, y, sids)

    # 1. Online rank-1 Cholesky addition + single-article (m=1) exact unlearning
    x_live = rng.normal(0.0, 0.15, size=(dim,)).astype(np.float64)
    assert eng.incremental_learn_vec("LIVE_STREAM_01", x_live, label=1) is True
    flip_res = eng.label_flip_exact("LIVE_STREAM_01", new_label=0)
    assert flip_res["flipped"] is True and flip_res["elapsed_ms"] < 25.0

    r_single = eng.unlearn_batch(["LIVE_STREAM_01"])
    assert r_single["matched"] == 1
    assert r_single["mode"] == "CHOLESKY_RANK1"
    assert r_single["l2_drift"] < 1e-13, f"Single Cholesky L2 drift too high: {r_single['l2_drift']}"

    # 2. Batch (m=50) Block-Woodbury exact campaign purge
    batch_drop = sids[:50]
    r_batch = eng.unlearn_batch(batch_drop)
    assert r_batch["matched"] == 50
    assert r_batch["mode"] == "BLOCK_WOODBURY"
    assert r_batch["l2_drift"] < 1e-13, f"Batch Woodbury L2 drift too high: {r_batch['l2_drift']}"


def test_dare_forest_and_merkle_exclusion():
    rng = np.random.default_rng(7)
    X_140 = rng.normal(0.0, 1.0, size=(120, 140)).astype(np.float32)
    y = (X_140[:, 0] + 0.5 * X_140[:, 128] > 0).astype(np.int32)
    sids = [f"DARE_{i}" for i in range(120)]

    rf = DaRERandomForestEngine(n_trees=8, max_depth=4)
    rf.fit_subspace(X_140, y, sids)
    elapsed_ms = rf.unlearn_indices({0, 1, 2})
    assert elapsed_ms >= 0.0
    probs = rf.predict_probs_subspace(X_140[:5])
    assert probs.shape == (5,) and np.all((probs >= 0.0) & (probs <= 1.0))

    ledger = SparseMerkleAuditLedger()
    ledger.register_batch(sids[:10])
    proof = ledger.revoke_and_prove(["DARE_0"], model_state_hashes={"cholesky": "abc123"})
    assert proof["is_excluded"] is True
    assert ledger.verify_exclusion("DARE_0", proof) is True


def test_zero_ghost_recall_qdrant_erase_and_networkx_graph():
    sid = "SYN_TEST_ZERO_GHOST_99"
    nid = "NEWS_TEST_ZERO_GHOST_99"
    title = "Unique Synthetic Transit Directive Geneva 9988"
    text = "Transit officials in Geneva confirmed synthetic schedule verification 9988."

    vector_store.index_live_dispatch(
        news_id=nid,
        title=title,
        text=text,
        source="QA Wire",
        category="World News",
        truth_label=0,
        sample_id=sid,
    )
    assert sid in vector_store.erase_index.sample_to_bucket

    c_hash = graph_engine.add_article_event_edges(
        sample_id=sid,
        news_id=nid,
        title=title,
        text=text,
        published_date="2022-01-15",
    )
    assert c_hash in graph_engine.canonical_event_index

    # Recycled historical news detection check
    tl_check = graph_engine.verify_timeline(
        f"BREAKING TONIGHT: {title}",
        "Happening now: Transit officials in Geneva confirmed synthetic schedule verification 9988.",
    )
    assert tl_check["recycled_archive_hijack"] is True

    # Phase 1 Purge -> Zero ghost recall
    assert vector_store.remove_evidence_by_identifier(sid, title) is True
    assert sid not in vector_store.erase_index.sample_to_bucket

    removed_graph = graph_engine.purge_article(sid, title)
    assert removed_graph >= 1
    assert c_hash not in graph_engine.canonical_event_index


def test_byzantine_guard_and_inference_routing():
    hold = unlearning_engine.check_byzantine_guard("S1", source="Reuters", cholesky_shift_l2=0.01, force_override=False)
    assert hold["allowed"] is False and hold["status"] == "ADMIN_AUDIT_HOLD"
    over = unlearning_engine.check_byzantine_guard("S1", source="Reuters", cholesky_shift_l2=0.01, force_override=True)
    assert over["allowed"] is True

    fake_v = execute_hybrid_inference(
        "Cricket Match Hoax",
        "Official wire shocked as batsman scored 950 runs off 12 balls in IPL semifinal.",
        source="ViralRumor",
        fast_mode=True,
    )
    assert fake_v["prediction"] == "FAKE"

    ht_v = execute_hybrid_inference(
        "UN Summit Geneva Half-Truth",
        "UN Security Council convened on Tuesday in Geneva while unverified social posts claimed all civilian flights worldwide are permanently grounded tonight.",
        source="SocialWire",
        fast_mode=True,
    )
    assert ht_v["prediction"] == "PARTIALLY_TRUE_MISLEADING"
    assert "counterfactual_explainer" in ht_v


def test_fp16_cache_proposed_hybrid_and_ram():
    # Verify Live & Research strategy execution for algorithm_5_dare_forest and canonical algorithm_4_hybrid (with legacy alias)
    r5 = multi_model_suite.run_strategy("algorithm_5_dare_forest", "SYN_TEST_DARE", "Test DaRE", "Forensic body text")
    r4 = multi_model_suite.run_strategy("algorithm_4_hybrid", "SYN_TEST_UNIF4", "Test Unified Master", "Unified hybrid body text")
    r6_alias = multi_model_suite.run_strategy("algorithm_6_proposed_hybrid", "SYN_TEST_PROP6", "Test Alias v2", "Proposed hybrid body text")
    assert r5.algorithm_id == "algorithm_5_dare_forest"
    assert r4.algorithm_id == "algorithm_4_hybrid"
    assert r4.is_recommended is True
    assert r6_alias.algorithm_id == "algorithm_4_hybrid"

    # Verify compressed FP16 cache on disk
    import config
    npz_path = config.SISA_ADAPTERS_DIR / "partitions" / "emb_cache_524d_train.npz"
    assert npz_path.exists(), f"Expected FP16 cache at {npz_path}"
    loaded = np.load(npz_path, allow_pickle=False)
    assert loaded["vecs"].dtype == np.float16
    assert npz_path.stat().st_size < 15 * 1024 * 1024


def test_official_corporate_document_accuracy():
    """Verify official SEBI/BSE corporate filings & central bank bulletins score REAL while hoaxes score FAKE."""
    from app.main import execute_hybrid_inference

    dodla_v = execute_hybrid_inference(
        title="Outcome of Board Meeting held on February 04, 2025 pursuant to Regulation 30 and Regulation 33 of SEBI (LODR) Regulations, 2015",
        text=(
            "DODLA DAIRY LIMITED CIN L15209TG1995PLC020324. The Board of Directors of Dodla Dairy Limited approved "
            "the Unaudited Consolidated Financial Results for the quarter ended December 31, 2024 with Limited Review "
            "Report issued by Statutory Auditors B S R & Co LLP. Revenue Rs 9,012.40 million, EBITDA Rs 884.10 million, "
            "PAT Rs 562.30 million. Forward-looking statements involve business uncertainties."
        ),
        source="Uploaded Document",
        author="Company Secretary",
        fast_mode=True,
    )
    assert dodla_v["prediction"] == "REAL" and dodla_v["risk_band"] == "LOW_RISK_FACTUAL", dodla_v

    rbi_v = execute_hybrid_inference(
        title="Reserve Bank of India keeps repo rate unchanged at 6.50 percent in MPC review",
        text="Reserve Bank of India Governor chaired the Monetary Policy Committee meeting in Mumbai and maintained FY25 growth projection at 7.0 percent.",
        source="RBI Central Bulletin",
        author="RBI Bureau",
        fast_mode=True,
    )
    assert rbi_v["prediction"] == "REAL" and rbi_v["risk_band"] == "LOW_RISK_FACTUAL", rbi_v

    hoax_v = execute_hybrid_inference(
        title="URGENT RBI BANNING 500 RUPEE NOTES TONIGHT AT MIDNIGHT",
        text="Forward to all groups before deleted! RBI has secretly ordered banks to freeze and withdraw all 500 currency notes starting midnight tonight!",
        source="WhatsApp Forward",
        author="Anonymous",
        fast_mode=True,
    )
    assert hoax_v["prediction"] == "FAKE" and hoax_v["fake_probability"] >= 0.70, hoax_v

    # Local hyper-local & unknown factual reporting with zero pre-cached corpus evidence must NOT false-flag FAKE
    local_v = execute_hybrid_inference(
        title="Greater Warangal Municipal Corporation opens new drinking water pipeline in Hanamkonda",
        text="Municipal officials inaugurated the newly laid 12 km distribution pipeline covering three wards in Hanamkonda to improve daily water supply pressure.",
        source="Citizen Reporter",
        author="Srinivas Rao",
        fast_mode=True,
    )
    assert local_v["prediction"] == "REAL" and local_v["risk_band"] == "LOW_RISK_FACTUAL", local_v

    unknown_fact_v = execute_hybrid_inference(
        title="Public Works Department begins culvert repair work near Kanchipuram bypass",
        text="Commuters are advised to use the eastern service lane for four days while drainage slabs are replaced near the highway junction.",
        source="District Bulletin",
        author="Karthik S",
        fast_mode=True,
    )
    assert unknown_fact_v["prediction"] == "REAL" and unknown_fact_v["risk_band"] == "LOW_RISK_FACTUAL", unknown_fact_v

    atm_hoax = execute_hybrid_inference(
        title="URGENT ALERT ALL ATMS CLOSING NATIONWIDE TONIGHT FREEZE BANK ACCOUNTS!",
        text="Forward to 10 friends immediately before deleted! Government ordering total banking freeze and ATM shutdown across India at midnight!",
        source="WhatsApp Forward",
        author="Anonymous",
        fast_mode=True,
    )
    assert atm_hoax["prediction"] == "FAKE" and atm_hoax["fake_probability"] >= 0.70, atm_hoax

    sc_ruling = execute_hybrid_inference(
        title="Supreme Court Bars Thiruparankundram Sikandar Dargah From Hoisting Flag At Disputed Tree For Urs Festival",
        text=(
            "On December 10, 2026, the Supreme Court barred the Thiruparankundram Sikandar Badushah Dargah in Madurai "
            "from hoisting its ceremonial flag at a disputed tree outside the dargah for the Urs and Sandanakoodu "
            "festivals, while permitting the festivals and banning animal sacrifice or non-vegetarian food on the hill."
        ),
        source="Independent Reporter",
        author="Legal Correspondent",
        fast_mode=True,
    )
    assert sc_ruling["prediction"] == "REAL" and sc_ruling["risk_band"] == "LOW_RISK_FACTUAL", sc_ruling
    assert sc_ruling["subclaim_analysis"]["is_half_truth"] is False, sc_ruling["subclaim_analysis"]


def test_zero_egress_propagation_and_document_title():
    """Verify WebsitePropagationTracker triggers zero SQL find() scans and PDF title heuristic skips raw CIN header lines."""
    from app.retrieval.external_verifiers import website_propagation_tracker
    from app.utils.document_parser import parse_base64_document
    import base64

    class GuardedCol:
        def find(self, *args, **kwargs):
            raise AssertionError("measure_website_diffusion must NOT query remote SQL collections")

    website_propagation_tracker.record_diffusion_event(
        news_id="NEWS_ZERO_EGRESS_1",
        sample_id="SYN_ZERO_1",
        platform="SmritiShuddhi Web",
        action="ingest",
        title="Dodla Dairy Limited Financial Filing",
    )
    diff = website_propagation_tracker.measure_website_diffusion(
        GuardedCol(), "Dodla Dairy Limited Financial Filing", "Official corporate release"
    )
    assert diff["similar_site_submissions"] >= 1
    website_propagation_tracker.purge_propagation_trace(["NEWS_ZERO_EGRESS_1", "SYN_ZERO_1"])

    sample_txt = (
        "CIN: L15209TG1995PLC020324\n"
        "Page 1\n"
        "Sub: Outcome of Board Meeting for Unaudited Q3 Financial Results\n"
        "Revenue from operations reached Rs 901 crore.\n"
    ).encode("utf-8")
    parsed = parse_base64_document("dodla.txt", base64.b64encode(sample_txt).decode("ascii"))
    assert "Outcome of Board Meeting" in parsed["title"], parsed


def test_unlearned_history_archive_and_restore():
    """Verify unlearning (manual + auto) archives an isolated compressed backup with ZERO model influence and clean restore."""
    from fastapi import BackgroundTasks
    from app.main import (
        news_col,
        settings_col,
        auto_unlearn_expired_fake_articles,
        _compute_model_probe,
        _record_unlearned_history_entry,
        _load_unlearned_history,
        _save_unlearned_history,
        get_unlearned_history,
        restore_unlearned_article,
        _hard_delete_target_from_all_stores,
    )
    from app.unlearning.engine import unlearning_engine

    nid = "NEWS_RESTORE_TEST_99"
    sid = "SYN_U_RESTORE99"
    title = "Restorable Official Corporate Test Release"
    body = "Dodla Dairy Limited corporate filing test verification body text."
    # Simulate an old BLOCKED_HIGH_RISK_FAKE item that triggers 24h MODEL_AUTO_UNLEARN
    try:
        news_col.insert_one({
            "news_id": nid,
            "sample_id": sid,
            "title": title,
            "text": body,
            "category": "Banking & Economy",
            "source": "Uploaded Document",
            "author": "Editorial Tester",
            "fake_probability": 0.85,
            "tag": "FAKE",
            "status": "BLOCKED_HIGH_RISK_FAKE",
            "action_recommended": "FLAG_FOR_ADMIN_REVIEW_OR_REVOCATION",
            "created_at": "2020-01-01T00:00:00+00:00",
        })
        ttl_res = auto_unlearn_expired_fake_articles(ttl_hours=1.0, dry_run=False)
        assert nid in ttl_res.get("expired_news_ids", []), ttl_res

        # Confirm 0 residual influence on models while sitting in isolated backup vault
        probe = _compute_model_probe(title, skip_resync=True)
        assert probe.get("memorization_status") == "ZERO_RESIDUAL_MEMORIZATION", probe
        assert float(probe.get("residual_influence_score", 1.0)) == 0.0, probe
        assert probe.get("database_matches") == 0 and probe.get("svm_matrix_matches") == 0

        hist = get_unlearned_history()
        matched = [it for it in hist.get("history", []) if it.get("news_id") == nid]
        assert len(matched) == 1, hist
        assert matched[0].get("unlearn_origin") == "MODEL_AUTO_UNLEARN"
        assert "payload_z" in matched[0] and "text" not in matched[0]

        # Admin restores mistakenly auto-unlearned article cleanly
        res = restore_unlearned_article(nid, BackgroundTasks())
        assert res["success"] is True and res["news_id"] == nid
        assert sid not in set(unlearning_engine.get_purged_ids())
        assert news_col.find_one({"news_id": nid}) is not None

        # Verify confidence-gated REAL news IS learned online + provisional FAKE can exact-flip cleanly
        from app.main import multi_model_suite
        sid_live_real = "SYN_U_LIVEREAL_01"
        enroll_r = multi_model_suite.online_learn_article(
            sample_id=sid_live_real,
            title="Dodla Dairy opens new solar pasteurization unit in Andhra Pradesh",
            text="Dodla Dairy Limited inaugurated a 2 MW rooftop solar facility supporting cold-chain milk processing across Andhra Pradesh.",
            label=0,
            category="Banking & Economy",
            refit_sisa=False,
            refit_baseline=False,
        )
        assert enroll_r["enrolled"] is True and sid_live_real in multi_model_suite.cholesky_engine.sample_id_to_idx
        flip = multi_model_suite.cholesky_engine.label_flip_exact(sid_live_real, 1)
        assert flip["flipped"] is True and multi_model_suite.cholesky_engine.y_vector[multi_model_suite.cholesky_engine.sample_id_to_idx[sid_live_real]] == 1.0
        multi_model_suite.purge_residual_target_traces([sid_live_real])
        assert sid_live_real not in multi_model_suite.cholesky_engine.sample_id_to_idx
        # Verify purged_tombstones setting also removed nid/sid
        tomb_row = settings_col.find_one({"setting_key": "purged_tombstones"})
        if tomb_row and tomb_row.get("setting_value"):
            import json as _json
            tomb_data = _json.loads(tomb_row["setting_value"])
            assert sid not in tomb_data.get("ids", [])
            assert nid not in tomb_data.get("ids", [])
    finally:
        # Clean up test artifacts from SQLite/stores/history vault
        _hard_delete_target_from_all_stores(sample_ids=[sid], news_ids=[nid], titles=[title], texts=[body])
        _save_unlearned_history([it for it in _load_unlearned_history() if it.get("news_id") != nid])
        unlearning_engine.remove_tombstones([nid, sid], [title])


def test_submissions_dynamic_count_edit_reverify_and_multidomain():
    """Verify dynamic per-author submission counts, post-publish edit fake detection & quarantine, 13-class routing, and justified XAI statements."""
    from fastapi import BackgroundTasks
    from app.main import (
        news_col,
        get_user_submissions,
        update_news_article,
        NewsUpdateRequest,
        _invalidate_api_caches,
        _hard_delete_target_from_all_stores,
        multi_model_suite,
        execute_hybrid_inference,
    )
    from app.retrieval.news_feed import categorize_headline

    # 1. Universal 13-class classification accuracy check
    assert categorize_headline("ICMR releases dengue clinical vaccine protocol", "National hospital immunization guidelines issued.") == "Health & Medical"
    assert categorize_headline("Delhi AQI pollution rises while green hydrogen solar targets accelerate", "Carbon emission report published.") == "Environment & Climate"
    assert categorize_headline("Supreme Court constitutional bench hears arbitration petition", "High Court judgment upheld in tribunal appeal.") == "Legal & Judiciary"
    assert categorize_headline("NTA announces JEE and UPSC university scholarship exam schedule", "CBSE syllabus and placement guidelines released.") == "Education & Jobs"
    assert categorize_headline("Hyderabad municipal corporation starts metro rail drainage upgrade", "District collector reviewed local ward water supply.") == "Local & Civic"

    # 2. Justified verdict statement + 21-track metrics inside fusion output
    inf = execute_hybrid_inference(
        title="ICMR publishes updated clinical immunization protocol for public hospitals",
        text="Ministry of Health and Family Welfare confirmed phased rollout across medical colleges with standard safety checks.",
        source="PIB Fact Check",
        author="Health Desk",
        fast_mode=True,
    )
    assert inf["xai"].get("justified_verdict_statement"), inf["xai"]
    ms = inf["xai"].get("metrics_summary", {})
    assert ms.get("active_tracks") == 21 and "hsdi" in ms and "ece" in ms, ms

    # 3. Dynamic per-author submissions count + post-publish altered fake quarantine
    nid = "NEWS_EDIT_QUARANTINE_01"
    sid = "SYN_U_EDITQ_01"
    orig_title = "Chennai civic water supply maintenance completed ahead of schedule"
    orig_body = "Local engineers restored full pipeline pressure across southern wards without disruption."
    fake_title = "URGENT SECRET SHOCK! FREEZE ALL BANK ACCOUNTS ATM CLOSING NATIONWIDE TONIGHT!"
    fake_body = "Forward to 10 groups immediately! Government ordering midnight banking shutdown and currency seizure before deleted!"
    author_unique = "UniqueReporter_VerifyCount_91"

    try:
        before_cnt = len(get_user_submissions(author=author_unique)["submissions"])
        assert before_cnt == 0, "Expected zero unrelated submissions for new author (no 35-article fallback)"

        news_col.insert_one({
            "news_id": nid,
            "sample_id": sid,
            "title": orig_title,
            "text": orig_body,
            "category": "Local & Civic",
            "source": "District Bulletin",
            "author": author_unique,
            "is_user_submission": True,
            "fake_probability": 0.12,
            "real_probability": 0.88,
            "risk_band": "LOW_RISK_FACTUAL",
            "tag": "REAL",
            "status": "PUBLISHED",
            "created_at": "2026-12-10T10:00:00+00:00",
        })
        _invalidate_api_caches()
        after_sub = get_user_submissions(author=author_unique)
        assert after_sub["count"] == 1 and len(after_sub["submissions"]) == 1, after_sub

        # Enroll old published version into ML model, then simulate Citizen editing it to inject FAKE news while requesting status="PUBLISHED"
        multi_model_suite.online_learn_article(
            sample_id=sid,
            title=orig_title,
            text=orig_body,
            category="Local & Civic",
            label=0,
            refit_sisa=False,
            refit_baseline=False,
        )
        assert sid in multi_model_suite.cholesky_engine.sample_id_to_idx

        edit_res = update_news_article(
            nid,
            NewsUpdateRequest(
                title=fake_title,
                text=fake_body,
                status="PUBLISHED",
                reverify=True,
                editor_role="CITIZEN",
                force_status=False,
            ),
            BackgroundTasks(),
        )
        assert edit_res["reverified"] is True
        assert edit_res["alteration_flagged_fake"] is True, edit_res
        assert edit_res["article"]["status"] == "BLOCKED_HIGH_RISK_FAKE", edit_res["article"]["status"]
        assert sid not in multi_model_suite.cholesky_engine.sample_id_to_idx
    finally:
        _hard_delete_target_from_all_stores(
            sample_ids=[sid],
            news_ids=[nid],
            titles=[orig_title, fake_title],
            texts=[orig_body, fake_body],
        )
        _invalidate_api_caches()


def test_transparency_no_duplicates_and_real_pipeline():
    """Verify zero duplicate models, zero fake live benchmark rows, honest pre-flight analysis, Track I syndication dedup, Track M phonetics, 21-track honesty & graph self-improvement."""
    from app.unlearning.algorithms import ResearchDemoSandboxManager, research_demo_manager, _compute_empirical_mia_score
    from app.retrieval.knowledge_base import breaking_corroboration_engine
    from app.retrieval.external_verifiers import adversarial_defense
    from app.retrieval.graph_store import graph_engine
    from app.main import execute_hybrid_inference

    # 1. Zero duplicate models: exactly 6 distinct algorithms in Research Demo & Sandbox
    assert len(ResearchDemoSandboxManager.ALGORITHMS) == 6
    assert "algorithm_6_proposed_hybrid" not in ResearchDemoSandboxManager.ALGORITHMS

    # 2. Live fast execution returns ONLY the genuinely executed strategy (zero fake comparison rows)
    fast_target_doc = {
        "sample_id": "SYN_LIVE_HONEST_01",
        "title": "Reserve Bank issues updated digital payments framework",
        "text": "RBI published updated settlement circular for scheduled banks.",
        "category": "Banking & Economy",
        "fake_probability": 0.08,
    }
    fast_live = multi_model_suite.execute_fast_live(
        sample_id="SYN_LIVE_HONEST_01",
        sample_title="Reserve Bank issues updated digital payments framework",
        sample_text="RBI published updated settlement circular for scheduled banks.",
        target_doc=fast_target_doc,
        requested_strategy="algorithm_4_hybrid",
        auto_mode=False,
    )
    assert len(fast_live["results"]) == 1 and fast_live["results"][0]["algorithm_id"] == "algorithm_4_hybrid"
    assert fast_live["results"][0]["is_executed"] is True

    # 3. Pre-flight suitability analysis shows genuine Cholesky telemetry & None for unexecuted L2/MIA
    preflight = multi_model_suite.analyze_article_unlearning_suitability({
        "sample_id": "SYN_PREFLIGHT_01",
        "title": "National Highway authority completes expressway bridge inspection",
        "text": "Structural engineers verified span load tests cleanly across all six lanes.",
        "fake_probability": 0.14,
        "category": "Local & Civic",
    })
    assert preflight["measured_telemetry"]["cholesky_524d_leverage"] >= 0.0
    assert preflight["candidates"][0]["is_measured_run"] is False
    assert preflight["candidates"][0]["predicted_l2_parity"] is None
    assert preflight["candidates"][0]["predicted_mia_auc"] is None

    # 4. Research Demo clones measure REAL article-specific dynamics (loss, KL, delta_ece, storage, params_pct) without mutating live weights
    sb_a = research_demo_manager.prepare_sandbox({
        "news_id": "DEMO_HONEST_01",
        "sample_id": "SYN_DEMO_HONEST_01",
        "title": "ISRO completes cryogenic upper stage hot test at Mahendragiri",
        "text": "Engineers validated nominal chamber pressure over 650 seconds of firing for the upcoming mission milestone.",
        "category": "Tech & Science",
        "fake_probability": 0.12,
    })
    sb_b = research_demo_manager.prepare_sandbox({
        "news_id": "DEMO_HONEST_02",
        "sample_id": "SYN_DEMO_HONEST_02",
        "title": "URGENT FORWARD SECRET BANK FREEZE ATMS CLOSING NATIONWIDE TONIGHT!",
        "text": " ".join(["Forward immediately before deleted secret banking shutdown across all branches tonight."] * 6),
        "category": "Banking & Economy",
        "fake_probability": 0.94,
    })
    assert len(sb_a["clones"]) == 6 and len(sb_b["clones"]) == 6
    sb_a_res = research_demo_manager.run_selected_algorithms(
        sb_a["sandbox_id"],
        ["baseline_retrain", "algorithm_2_svm", "algorithm_5_dare_forest", "algorithm_4_hybrid"],
    )
    sb_b_res = research_demo_manager.run_selected_algorithms(
        sb_b["sandbox_id"],
        ["baseline_retrain", "algorithm_5_dare_forest", "algorithm_4_hybrid"],
    )
    ra_runs = sb_a_res["runs_by_algorithm"]
    rb_runs = sb_b_res["runs_by_algorithm"]
    assert len(ra_runs) == 4 and "output_kl_divergence" in ra_runs["algorithm_4_hybrid"]
    assert "delta_ece" in ra_runs["algorithm_4_hybrid"] and "target_loss_before" in ra_runs["algorithm_4_hybrid"]
    assert ra_runs["algorithm_2_svm"]["parameters_modified_pct"] != 0.5
    assert ra_runs["algorithm_5_dare_forest"]["parameters_modified_pct"] != 1.2
    assert ra_runs["algorithm_4_hybrid"]["storage_reclaimed_kb"] != rb_runs["algorithm_4_hybrid"]["storage_reclaimed_kb"]
    assert ra_runs["algorithm_4_hybrid"]["forget_prob_before"] != rb_runs["algorithm_4_hybrid"]["forget_prob_before"]
    assert ra_runs["algorithm_4_hybrid"]["speedup_vs_retrain"] != "--"
    research_demo_manager.clear_sandbox(sb_a["sandbox_id"])
    research_demo_manager.clear_sandbox(sb_b["sandbox_id"])

    # Also verify GET /api/v1/unlearning/benchmark/all uses actual corpus article & leaves no BENCH_ trace
    from app.main import get_all_unlearning_benchmark
    bench_all = get_all_unlearning_benchmark(forget_count=1)
    assert len(bench_all["results"]) == 6
    assert "BENCH_" not in str(multi_model_suite.cholesky_engine.sample_ids)

    # 5. Empirical Rank-MIA AUC sanity
    mia_sep = _compute_empirical_mia_score([0.99, 0.98], np.array([0.10, 0.12, 0.15, 0.20]))
    assert mia_sep["mia_auc"] > 0.85

    # 6. Track I Syndication De-Duplication: copy-paste non-Tier-1 articles collapse to effective_sources = 1.0
    class _MockCursor(list):
        def limit(self, n):
            return self[:n]

    class MockSyndicationCol:
        def find(self, *args, **kwargs):
            return _MockCursor([
                {"title": "Secret govt order closing all highways tonight", "text_preview": "Forward before deleted government closing all highways tonight across cities", "source": "RumorBlogA"},
                {"title": "Secret govt order closing all highways tonight!", "text_preview": "Forward before deleted government closing all highways tonight across cities", "source": "RumorBlogB"},
            ])
    corr = breaking_corroboration_engine.corroborate_breaking_story(
        title="Secret govt order closing all highways tonight",
        text="Forward before deleted government closing all highways tonight across cities.",
        news_collection=MockSyndicationCol(),
        claim_criticality=0.8,
    )
    assert corr["syndication_clusters_collapsed"] >= 1
    assert corr["distinct_publishers_count"] == 1.0

    # 7. Track M Indic Phonetic Canonicalizer active inside sanitize flow
    adv = adversarial_defense.analyze_and_sanitize("Sarkaar announces sarkar digital portal", "Sarkaar ne nya portal launch किया")
    assert int(adv.get("phonetic_variants_normalized", 0)) >= 1 and len(adv.get("phonetic_soundex_codes", [])) >= 1

    # 8. 21-Track honest detail dictionary + Continuous Graph event enrollment & cleanup
    ver = execute_hybrid_inference("ISRO weather satellite relay normal", "Telemetry nominal across ground stations.", fast_mode=True)
    assert ver["evaluation_tracks_detail"]["Track_P_FactCheck_API_Registry"] == "SKIPPED_FAST_MODE"
    assert ver["tracks_executed_count"] + ver["tracks_skipped_count"] == 21
    graph_engine.add_article_event_edges("SYN_G_EV_01", "NEWS_G_EV_01", "ISRO Gaganyaan pad abort test", "Test vehicle safely recovered.")
    purged_e = graph_engine.purge_article("SYN_G_EV_01")
    assert purged_e >= 1


def test_provisional_24h_publishing_and_admin_sla():
    """Verify breaking/half-truth/moderate/future-watch stories publish immediately to public wire while
    routing to Admin 24h verification queue with zero ML weight contamination until Admin approves or 24h SLA expires."""
    from fastapi import BackgroundTasks
    from starlette.requests import Request
    from app.main import (
        NewsSubmitRequest,
        submit_news,
        get_published_news,
        get_admin_queue,
        approve_news,
        reject_news,
        auto_unlearn_expired_fake_articles,
        news_col,
        multi_model_suite,
    )

    mock_req = Request({"type": "http", "headers": [], "client": ("127.0.0.1", 12345), "method": "POST", "path": "/api/v1/news/submit"})

    # 1. Future Forecast Watch / Developing provisional article -> PUBLISHED + PROVISIONAL_ADMIN_REVIEW_24H + isolated from ML
    res = submit_news(
        NewsSubmitRequest(
            title="Analysts project domestic 10g gold could cross 1.6 lakh by next quarter",
            text=(
                "Precious metals analysts forecast that domestic gold prices will rise toward Rs 1.6 lakh per 10 grams "
                "over upcoming market quarters if global treasury yields ease and festive bullion demand accelerates."
            ),
            source="Citizen Economic Desk",
            author="Reporter Test QA",
            category="Banking & Economy",
            bypass_cache=True,
        ),
        BackgroundTasks(),
        mock_req,
    )
    nid = res["news_id"]
    sid = res["sample_id"]
    nid2 = ""
    try:
        assert res["status"] == "PUBLISHED", f"Expected PUBLISHED, got {res}"
        assert res["action_recommended"] == "PROVISIONAL_ADMIN_REVIEW_24H", f"Expected provisional 24h SLA, got {res['action_recommended']}"
        assert res["provisional_review"] is True
        assert res["admin_sla_hours"] == 24
        assert res["enrolled_in_ml_weights"] is False
        assert sid not in multi_model_suite.cholesky_engine.sample_id_to_idx
        assert sid not in multi_model_suite.dare_engine.sample_id_to_idx

        feed_ids = {a["news_id"] for a in get_published_news(nocache=True)["news"]}
        assert nid in feed_ids

        q = get_admin_queue(refresh=True)
        pending_ids = {a["news_id"]: a for a in q["pending_review"]}
        verified_ids = {a["news_id"] for a in q["recent_verified_news"]}
        assert nid in pending_ids
        assert pending_ids[nid]["is_provisional_published"] is True
        assert nid not in verified_ids

        # Approve transitions provisional -> full broadcast & enrolls cleanly in ML weights
        approve_news(nid, BackgroundTasks())
        assert sid in multi_model_suite.cholesky_engine.sample_id_to_idx
        approved_doc = news_col.find_one({"news_id": nid})
        assert approved_doc["action_recommended"] == "ALLOW_AUTOMATIC_BROADCAST"

        # 2. Verify >24h unreviewed provisional half-truth / moderate item escalates into quarantine cleanly
        res2 = submit_news(
            NewsSubmitRequest(
                title="Reserve Bank releases quarterly policy bulletin; unverified social posts claim bank freeze",
                text=(
                    "The Reserve Bank of India released its quarterly policy bulletin in Mumbai today reviewing liquidity operations. "
                    "Separately, unverified social posts claim a secret order will freeze all bank accounts tonight."
                ),
                source="Citizen SLA QA",
                author="Reporter Test QA 2",
                category="Banking & Economy",
                bypass_cache=True,
            ),
            BackgroundTasks(),
            mock_req,
        )
        nid2 = res2["news_id"]
        assert res2["provisional_review"] is True, f"Expected provisional_review=True, got {res2}"
        assert res2["status"] == "PUBLISHED"
        assert res2["action_recommended"] == "PROVISIONAL_ADMIN_REVIEW_24H"
        assert res2["enrolled_in_ml_weights"] is False
        news_col.update_one({"news_id": nid2}, {"$set": {"created_at": "2020-01-01T00:00:00Z"}})
        sla_out = auto_unlearn_expired_fake_articles(ttl_hours=24.0, dry_run=False)
        assert nid2 in (sla_out.get("provisional_escalated_ids") or []), f"Expected escalation in {sla_out}"
        escalated_doc = news_col.find_one({"news_id": nid2})
        assert escalated_doc["status"] == "BLOCKED_HIGH_RISK_FAKE"
    finally:
        for clean_id in (nid, nid2):
            if clean_id:
                try:
                    reject_news(clean_id, BackgroundTasks())
                except Exception:
                    pass


def test_probe_truncation_leak_fix_7d_history_and_research_probe():
    """Verify: (1) unlearning + truncated prefix probe returns 0.0000% (no duplicate leak & proper 0-100% scale),
    (2) unlearned history entries auto-expire after 7 days based on unlearned_at timestamp,
    (3) Research Lab clones include real per-algorithm Probe Memory & Retain delta details."""
    import time
    from fastapi import BackgroundTasks
    from starlette.requests import Request
    from app.main import (
        NewsSubmitRequest,
        UnlearningExecutionRequest,
        submit_news,
        execute_unlearning,
        _compute_model_probe,
        _load_unlearned_history,
        _save_unlearned_history,
        get_unlearned_history,
        reject_news,
        multi_model_suite,
        unlearning_engine,
        news_col,
    )
    from app.unlearning.algorithms import research_demo_manager

    mock_req = Request({"type": "http", "headers": [], "client": ("127.0.0.1", 12345), "method": "POST", "path": "/api/v1/news/submit"})
    sc_title = "Supreme Court Bars Thiruparankundram Sikandar Dargah From Hoisting Flag At Disputed Tree For Urs Festival"
    sc_text = (
        "On December 10, 2026, the Supreme Court barred the Thiruparankundram Sikandar Badushah Dargah in Madurai "
        "from hoisting its ceremonial flag at a disputed tree outside the dargah for the Urs and Sandanakoodu festivals, "
        "while permitting the festivals and banning animal sacrifice or non-vegetarian food on the hill."
    )
    # Create two duplicate copies (simulating wire + citizen submission duplication edge case)
    r1 = submit_news(NewsSubmitRequest(title=sc_title, text=sc_text, source="Live Wire Test", author="Reporter A", category="Legal & Judiciary", bypass_cache=True), BackgroundTasks(), mock_req)
    r2 = submit_news(NewsSubmitRequest(title=sc_title, text=sc_text, source="Citizen Wire Test", author="Reporter B", category="Legal & Judiciary", bypass_cache=True), BackgroundTasks(), mock_req)
    nid1, sid1 = r1["news_id"], r1["sample_id"]
    nid2, sid2 = r2["news_id"], r2["sample_id"]

    try:
        # Before unlearning: active probe must show percentage scale > 1.0 (e.g. 65.0..100.0), NOT 1.0%
        pre_probe = _compute_model_probe("Supreme Court Bars Thiruparankundram Sikandar Dargah Fro")
        assert pre_probe["memorization_status"] == "ACTIVE_IN_TRAINING_SHARD"
        assert pre_probe["residual_influence_pct"] >= 65.0, f"Expected percentage scale >= 65.0, got {pre_probe}"

        # Unlearn via AUTO_BEST (Live mode optimal auto-selector) -> must purge primary AND duplicate title rows cleanly
        res_u = execute_unlearning(
            UnlearningExecutionRequest(
                sample_id=sid1,
                news_id=nid1,
                title=sc_title,
                text=sc_text,
                strategy="AUTO_BEST",
                auto_select_best=True,
                force_override=True,
            ),
            BackgroundTasks(),
        )
        assert res_u.get("status") != "ADMIN_AUDIT_HOLD"
        post_probe = _compute_model_probe("Supreme Court Bars Thiruparankundram Sikandar Dargah Fro")
        assert post_probe["memorization_status"] != "ACTIVE_IN_TRAINING_SHARD", f"Probe leaked active trace: {post_probe}"
        assert post_probe["residual_influence_pct"] == 0.0
        assert post_probe["residual_influence_score"] == 0.0
        assert post_probe["database_matches"] == 0
        assert post_probe["svm_matrix_matches"] == 0
        assert post_probe["cholesky_matches"] == 0
        assert post_probe["dare_matches"] == 0
        assert len(post_probe["present_in_shards"]) == 0

        # 2. 7-day auto-expiry on Unlearned History vault
        orig_hist = _load_unlearned_history()
        old_ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 8 * 86400))
        fresh_ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 60))
        test_hist = [
            {"news_id": "HIST_FRESH_01", "sample_id": "SYN_H_F1", "title": "Fresh unlearned dispatch", "unlearned_at": fresh_ts, "unlearned_strategy": "algorithm_4_hybrid", "restored": False},
            {"news_id": "HIST_EXPIRED_01", "sample_id": "SYN_H_E1", "title": "Expired >7d dispatch", "unlearned_at": old_ts, "unlearned_strategy": "algorithm_4_hybrid", "restored": False},
        ]
        _save_unlearned_history(test_hist)
        try:
            h_resp = get_unlearned_history()
            returned_ids = {h["news_id"] for h in h_resp["history"]}
            assert "HIST_FRESH_01" in returned_ids
            assert "HIST_EXPIRED_01" not in returned_ids, f"Expired >7d entry was not removed: {h_resp}"
            assert h_resp["retention_days"] == 7 and h_resp["expired_pruned_count"] >= 1
            fresh_row = next(h for h in h_resp["history"] if h["news_id"] == "HIST_FRESH_01")
            assert int(fresh_row.get("retention_remaining_seconds", 0)) > 5 * 86400
            assert "left" in str(fresh_row.get("retention_remaining_label", ""))
        finally:
            _save_unlearned_history(orig_hist)

        # 3. Research Lab per-clone Probe Memory & Retain ΔF1 check across all 6 clones
        sb = research_demo_manager.prepare_sandbox({
            "news_id": "LAB_PROBE_01",
            "sample_id": "SYN_LAB_PROBE_01",
            "title": "National Statistical Office publishes quarterly inflation update",
            "text": "Official bulletin noted headline consumer food index stabilized across major urban centres.",
            "category": "Banking & Economy",
            "fake_probability": 0.11,
        })
        lab_res = research_demo_manager.run_selected_algorithms(
            sb["sandbox_id"],
            ["baseline_retrain", "algorithm_1_sisa", "algorithm_2_svm", "algorithm_3_lora", "algorithm_5_dare_forest", "algorithm_4_hybrid"],
        )
        runs = lab_res["runs_by_algorithm"]
        assert len(runs) == 6
        for aid, r in runs.items():
            pm = r.get("probe_memory") or {}
            assert pm.get("residual_influence_pct") == 0.0, f"{aid} probe leak: {pm}"
            assert pm.get("memorization_status") == "ZERO_RESIDUAL_MEMORIZATION"
            assert "retain_f1_delta_pct" in pm and bool(pm.get("probe_detail"))
        research_demo_manager.clear_sandbox(sb["sandbox_id"])
    finally:
        unlearning_engine.remove_tombstones(identifiers=[nid1, sid1, nid2, sid2], titles=[sc_title])
        for nid in (nid1, nid2):
            try:
                news_col.delete_many({"news_id": nid})
            except Exception:
                pass


if __name__ == "__main__":
    test_unified_524d_tensor_and_indic_phonetic()
    test_single_and_batch_cholesky_woodbury_exactness()
    test_dare_forest_and_merkle_exclusion()
    test_zero_ghost_recall_qdrant_erase_and_networkx_graph()
    test_byzantine_guard_and_inference_routing()
    test_fp16_cache_proposed_hybrid_and_ram()
    test_official_corporate_document_accuracy()
    test_zero_egress_propagation_and_document_title()
    test_unlearned_history_archive_and_restore()
    test_submissions_dynamic_count_edit_reverify_and_multidomain()
    test_transparency_no_duplicates_and_real_pipeline()
    test_provisional_24h_publishing_and_admin_sla()
    test_probe_truncation_leak_fix_7d_history_and_research_probe()
    print("ALL_EXACTNESS_AND_ARCHITECTURE_TESTS_PASSED")
