"""
Unit test for Gate G8: Development dry-run runner on dev_set.json.
"""

import tempfile
from pathlib import Path
from src.eval.dev_runner import run_development_dry_run


def test_dev_dry_run_execution():
    with tempfile.TemporaryDirectory() as tmpdir:
        summary = run_development_dry_run(
            dev_set_path="data/benchmark/dev_set.json",
            output_dir=tmpdir,
            arm_ids=["A0", "A", "B"],  # Run subset for quick unit test
        )
        assert summary["total_items"] == 12
        assert "A0" in summary["arms"]
        assert "A" in summary["arms"]
        assert "B" in summary["arms"]
        assert Path(tmpdir, "summary.json").exists()
        assert Path(tmpdir, "predictions_arm_A.json").exists()
