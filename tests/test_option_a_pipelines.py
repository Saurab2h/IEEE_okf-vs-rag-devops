"""Unit tests for Option A pipelines (RQ2/RQ5b matrix & runner, RQ3 fidelity audit, RQ4 economics)."""

import json
from pathlib import Path

from src.changes.matrix_generator import generate_change_matrix
from src.eval.rq2_runner import paired_cluster_bootstrap, exact_paired_sign_test, run_rq2_evaluation
from src.okf.fidelity_audit import extract_okf_claims, screen_claims_heuristic, export_fidelity_audit_sample, two_phase_cluster_bootstrap
from src.analysis.rq4_economics import compute_2d_breakeven
from src.arms.retriever import CorpusStore


def test_change_matrix_exact_preregistered_counts():
    m = generate_change_matrix(seed=42)
    assert m["k_events"] == 40
    assert m["total_probes"] == 120
    assert m["counts_by_type"] == {"add": 6, "modify": 6, "delete": 15, "contradict": 6, "version": 7}


def test_rq2_dry_run_and_bootstrap(tmp_path):
    m_path = tmp_path / "matrix.json"
    m = generate_change_matrix(seed=42)
    # Use a 4-event slice (2 modify + 2 delete) for fast unit test
    m_slice = dict(m)
    m_slice["events"] = [e for e in m["events"] if e["event_type"] == "modify"][:2] + \
                        [e for e in m["events"] if e["event_type"] == "delete"][:2]
    m_path.write_text(json.dumps(m_slice))

    res = run_rq2_evaluation(matrix_path=m_path, out_dir=tmp_path / "out", family="llama", dry_run=True)
    assert res["k_events"] == 4
    assert res["rq5b_deletion_zombie_rate"]["n_events"] == 2

    boot = paired_cluster_bootstrap([0.5, 0.2, 0.4, 0.3], [0.8, 0.6, 0.7, 0.5], n_resamples=200, seed=42)
    assert boot["delta_a_plus_minus_b"] < 0
    st = exact_paired_sign_test([0, 1, 0], [1, 1, 1])
    assert st["n_events"] == 3


def test_rq3_fidelity_audit_export(tmp_path):
    store = CorpusStore.get_instance()
    claims = extract_okf_claims(Path("data/okf_bundle"), store)
    assert len(claims) >= 100
    screened = screen_claims_heuristic(claims, store)
    res = export_fidelity_audit_sample(
        screened=screened,
        store=store,
        worksheet_md=tmp_path / "fid.md",
        export_json=tmp_path / "fid.json",
        n_sample=40,
        seed=42,
    )
    assert res["n_sample"] == 40
    # Simulate binary verdicts for two-phase estimator test
    for r in res["records"]:
        r["human_error_verdict"] = 0
    est = two_phase_cluster_bootstrap(screened, res["records"], n_resamples=100, seed=42)
    assert est["n_concepts"] == 39


def test_rq4_economics_computes_grid():
    res = compute_2d_breakeven(Path("runs/g10_confirmatory_final/summary.json"))
    assert "A+" in res["mean_t_query"]
    assert len(res["breakeven_grid"]) > 0
