"""
Unit tests for RunLogger.
Verifies hardware environment capture, config hash generation, and immutable run file creation.
"""

import json
import tempfile
from pathlib import Path
from src.ledger.logger import RunLogger, compute_dict_hash


def test_config_hash_consistency():
    c1 = {"seed": 42, "model": "llama"}
    c2 = {"model": "llama", "seed": 42}
    assert compute_dict_hash(c1) == compute_dict_hash(c2)


def test_run_logger_output():
    with tempfile.TemporaryDirectory() as tmpdir:
        config = {"test_key": "val", "seed": 123}
        logger = RunLogger(run_name="test_run", config=config, base_dir=tmpdir)

        logger.log_event({"event_type": "query", "arm": "A", "tokens": 150})
        logger.log_event({"event_type": "query", "arm": "B", "tokens": 200})

        meta = logger.finish(status="COMPLETED", extra_summary={"score": 1.0})

        run_dir = Path(tmpdir) / "test_run"
        meta_file = run_dir / "run_meta.json"
        results_file = run_dir / "results.json"

        assert meta_file.exists()
        assert results_file.exists()

        with open(meta_file, "r", encoding="utf-8") as f:
            saved_meta = json.load(f)
        assert saved_meta["status"] == "COMPLETED"
        assert saved_meta["total_events"] == 2
        assert "environment" in saved_meta
        assert saved_meta["environment"]["hardware_profile"] == "macOS, 16GB RAM, Apple Silicon M-series, 512GB SSD"

        with open(results_file, "r", encoding="utf-8") as f:
            saved_results = json.load(f)
        assert len(saved_results["events"]) == 2
