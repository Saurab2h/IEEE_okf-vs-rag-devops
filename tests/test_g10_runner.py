"""Unit tests for Gate G10 runner and LLMJudge backend integration."""

import json
import yaml
from pathlib import Path

from src.arms.backend import MockBackend
from src.eval.judge import LLMJudge
from src.eval.g10_runner import (
    ARM_CONFIGS,
    GENERATOR_FAMILIES,
    TEST_SET_SHA256,
    PREREG_SHA256,
    checkpoint_path,
    load_checkpoint,
    run_arm_family,
    save_checkpoint,
    verify_hashes,
)


def test_llm_judge_call_signature(tmp_path):
    """LLMJudge must call backend.generate(prompt=..., params=...) without TypeError."""
    backend = MockBackend(cache_dir=str(tmp_path / "cache"))
    judge = LLMJudge(backend=backend)
    verdict = judge.evaluate_claim(
        question="What command checks pod logs?",
        claim="Run kubectl logs to inspect pod logs.",
        predicted_answer="Run kubectl logs <pod-name> to inspect pod logs.",
    )
    assert isinstance(verdict, bool)


def test_g10_verify_hashes_passes():
    """Pre-flight hash verification must succeed on frozen test_set.json and preregistration.md."""
    verify_hashes()


def test_g10_checkpoint_roundtrip(tmp_path):
    """Checkpoint save and load must be atomic and lossless."""
    p = checkpoint_path(tmp_path, "A+", "llama")
    assert load_checkpoint(p) is None
    payload = {"arm_id": "A+", "family": "llama", "predictions": [{"item_id": "x"}]}
    save_checkpoint(p, payload)
    loaded = load_checkpoint(p)
    assert loaded == payload


def test_g10_arm_configs_match_g9_tuned():
    """G10 runner ARM_CONFIGS must match configs/g9_tuned.yaml."""
    g9 = yaml.safe_load(Path("configs/g9_tuned.yaml").read_text())
    for arm_id, cfg in g9["arms"].items():
        assert arm_id in ARM_CONFIGS
        for key in ("top_k", "evidence_token_budget", "relevance_threshold"):
            if key in cfg:
                assert ARM_CONFIGS[arm_id][key] == cfg[key]


def test_g10_run_arm_family_dry_run_end_to_end(tmp_path):
    """Exercise run_arm_family end-to-end with MockBackend to catch print/metric attribute bugs."""
    synthetic_items = [
        {
            "item_id": "syn-ans-1",
            "question_text": "How do you inspect pod logs?",
            "required_claims": ["Run kubectl logs to inspect pod logs."],
            "source_passage_ids": ["k8s-incident-003_c0012"],
            "is_answerable": True,
        },
        {
            "item_id": "syn-una-1",
            "question_text": "What is the unanswerable flag?",
            "required_claims": [],
            "source_passage_ids": [],
            "is_answerable": False,
        },
    ]
    res = run_arm_family(
        arm_id="A0",
        family_name="llama",
        family_config=GENERATOR_FAMILIES["llama"],
        items=synthetic_items,
        out_dir=tmp_path,
        dry_run=True,
        resume=False,
    )
    assert res["n_items"] == 2
    assert "abstention_accuracy_unanswerable" in res["generation_metrics"]
    # Verify resume skips cleanly
    res2 = run_arm_family(
        arm_id="A0",
        family_name="llama",
        family_config=GENERATOR_FAMILIES["llama"],
        items=synthetic_items,
        out_dir=tmp_path,
        dry_run=True,
        resume=True,
    )
    assert res2 == res


def test_ollama_backend_handles_token_repeat_limit(tmp_path):
    """Ollama 500 'token repeat limit reached' must return an explicit abort marker instead of crashing."""
    from unittest.mock import MagicMock, patch
    from src.arms.backend import OllamaBackend

    mock_resp = MagicMock()
    mock_resp.status_code = 500
    mock_resp.text = '{"error":"prediction aborted, token repeat limit reached"}'

    backend = OllamaBackend(cache_dir=str(tmp_path / "cache"))
    with patch("requests.post", return_value=mock_resp):
        res = backend.generate("Test prompt for repeat limit")
    assert "token repeat limit reached" in res.text
    assert res.completion_tokens == 0
