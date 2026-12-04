"""Unit tests for Gate G12 blinded human review export."""

import json
from pathlib import Path

from src.analysis.g12_human_review_export import export_human_review


def test_g12_export_counts_and_blinding(tmp_path):
    ws = tmp_path / "worksheet.md"
    ex = tmp_path / "export.json"
    bk = tmp_path / "blinding_key.json"
    res = export_human_review(
        run_dir=Path("runs/g10_confirmatory_final"),
        test_set_path=Path("data/benchmark/test_set.json"),
        worksheet_md_path=ws,
        export_json_path=ex,
        blinding_key_path=bk,
        seed=42,
    )
    assert res["n_failure_taxonomy"] == 15
    assert res["n_judge_disagreement"] == 12
    assert len(res["records"]) == 27

    ws_text = ws.read_text()
    # Strict blinding: no arm/family/judge metadata leaked in worksheet
    for forbidden in ("llama3.2", "qwen2.5", "mistral:7b", "llm_claim_recall", "mock_claim_recall"):
        assert forbidden not in ws_text

    # Blank verdict fields present
    for rec in res["records"]:
        assert rec["human_correctness_verdict"] == ""
        assert rec["claim_support_verdict"] == ""
        assert rec["abstention_verdict"] == ""
        assert rec["error_taxonomy"] == ""
        assert rec["reviewer_notes"] == ""

    key_data = json.loads(bk.read_text())
    assert len(key_data["key"]) == 27


def test_g12_redacted_copy_removes_arm_leakage(tmp_path):
    """Redacted G12 copy must preserve all 27 review IDs and strip echoed retriever arm tags."""
    import re
    from src.analysis.g12_human_review_export import export_redacted_copy

    red_md = tmp_path / "worksheet_redacted.md"
    red_json = tmp_path / "export_redacted.json"
    red = export_redacted_copy(
        source_export_json=Path("data/benchmark/G12_human_review_export.json"),
        redacted_worksheet_md=red_md,
        redacted_export_json=red_json,
    )
    assert len(red["records"]) == 27
    assert red["redacted_records_count"] == 13
    pat = re.compile(
        r"Hybrid OKF Concept|Effort-Matched Enriched|Plain Markdown Concept|OKF Index-Navigated Concept|Nav Tokens|\.okf|Score:\s*0\.\d+",
        re.IGNORECASE,
    )
    for rec in red["records"]:
        assert not pat.search(rec["candidate_answer"]), f"Leak remained in {rec['review_id']}"


def test_g12_round2_disjoint_and_unleaked(tmp_path):
    """Round 2 export must have zero question overlap with Round 1, zero arm leaks, and blank verdicts."""
    import re
    from src.analysis.g12_human_review_export import export_human_review

    r1_key = json.loads(Path("runs/g10_confirmatory_final/g12_blinding_key.json").read_text())
    r1_qids = {k["item_id"] for k in r1_key["key"]}

    r2_ws = tmp_path / "r2.md"
    r2_ex = tmp_path / "r2.json"
    r2_bk = tmp_path / "r2_key.json"
    res = export_human_review(
        run_dir=Path("runs/g10_confirmatory_final"),
        test_set_path=Path("data/benchmark/test_set.json"),
        worksheet_md_path=r2_ws,
        export_json_path=r2_ex,
        blinding_key_path=r2_bk,
        seed=20261204,
        exclude_key_path=Path("runs/g10_confirmatory_final/g12_blinding_key.json"),
        apply_redaction=True,
        review_prefix="REV2",
    )
    assert res["n_failure_taxonomy"] == 15
    assert res["n_judge_disagreement"] == 12

    r2_key = json.loads(r2_bk.read_text())
    r2_qids = {k["item_id"] for k in r2_key["key"]}
    assert r1_qids.isdisjoint(r2_qids)

    pat = re.compile(
        r"Hybrid OKF Concept|Effort-Matched Enriched|Plain Markdown Concept|OKF Index-Navigated Concept|Nav Tokens|\.okf|Score:\s*0\.\d+",
        re.IGNORECASE,
    )
    for rec in res["records"]:
        assert rec["review_id"].startswith("REV2-")
        assert not pat.search(rec["candidate_answer"])
        assert rec["human_correctness_verdict"] == ""
