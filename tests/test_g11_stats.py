"""Unit tests for Gate G11 pre-registered statistical analysis functions."""

import json
from pathlib import Path

from src.analysis.g11_stats import (
    analyze_g10_directory,
    clopper_pearson_95_ci,
    cochrans_q,
    exact_mcnemar,
    holm_step_down,
)


def test_exact_mcnemar_known_discordant():
    # b=10, c=0 -> two-sided exact binomial p = 2 * (0.5^10) = 1/512 = 0.001953125
    y1 = [1] * 10 + [0] * 5
    y2 = [0] * 10 + [0] * 5
    res = exact_mcnemar(y1, y2)
    assert res["b"] == 10
    assert res["c"] == 0
    assert abs(res["p_value"] - (2.0 / 1024.0)) < 1e-9


def test_holm_step_down_monotone():
    res = holm_step_down([0.005, 0.02, 0.04, 0.20], alpha=0.05)
    assert res[0]["reject_null"] is True   # 0.005 <= 0.0125
    assert res[1]["reject_null"] is False  # 0.02 > 0.01667
    assert res[2]["reject_null"] is False  # blocked by step-down
    assert res[3]["reject_null"] is False


def test_clopper_pearson_bounds():
    lo, hi = clopper_pearson_95_ci(0, 20)
    assert lo == 0.0
    assert 0.16 < hi < 0.18
    lo2, hi2 = clopper_pearson_95_ci(10, 20)
    assert abs((lo2 + hi2) / 2.0 - 0.5) < 1e-3


def test_cochrans_q_identical_arms():
    mat = [[1, 1, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1]]
    res = cochrans_q(mat)
    assert res["Q"] == 0.0
    assert res["df"] == 3


def test_analyze_g10_directory_synthetic(tmp_path):
    """Test analyze_g10_directory on synthetic G10 prediction files."""
    for arm in ("A", "A+", "B", "C"):
        evals = []
        for i in range(10):
            evals.append({
                "item_id": f"ans-{i}",
                "arm_id": arm,
                "is_answerable": True,
                "abstained": False,
                "claim_recall": 1.0 if (arm == "A+" or i < 5) else 0.0,
            })
        for i in range(4):
            evals.append({
                "item_id": f"una-{i}",
                "arm_id": arm,
                "is_answerable": False,
                "abstained": True,
                "claim_recall": 0.0,
            })
        pfile = tmp_path / f"predictions_arm_{arm}_family_llama.json"
        pfile.write_text(json.dumps({"arm_id": arm, "family": "llama", "item_evaluations": evals}))

    report = analyze_g10_directory(tmp_path)
    assert "llama" in report["families"]
    assert len(report["families"]["llama"]["rq1"]["contrasts"]) == 4
    assert report["families"]["llama"]["rq5a"]["A+"]["rate"] == 1.0
    assert "A+ vs B" in report["families"]["llama"]["rq5c"]
