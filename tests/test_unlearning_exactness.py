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
from app.unlearning.algorithms import CholeskyExactStreamEngine, DaRERandomForestEngine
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

    # 2. Batch (m=25) Block-Woodbury exact campaign purge
    batch_drop = sids[:25]
    r_batch = eng.unlearn_batch(batch_drop)
    assert r_batch["matched"] == 25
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


if __name__ == "__main__":
    test_unified_524d_tensor_and_indic_phonetic()
    test_single_and_batch_cholesky_woodbury_exactness()
    test_dare_forest_and_merkle_exclusion()
    test_zero_ghost_recall_qdrant_erase_and_networkx_graph()
    test_byzantine_guard_and_inference_routing()
    print("ALL_EXACTNESS_AND_ARCHITECTURE_TESTS_PASSED")
