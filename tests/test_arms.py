"""
Unit tests for experimental arms (A0, A, A+, B, C, B-plain).
Validates interface compliance, budget accounting, and abstention handling.
"""

import tempfile
import pytest
from src.arms import get_arm, ARM_REGISTRY
from src.arms.backend import MockBackend


@pytest.fixture
def mock_backend():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield MockBackend(cache_dir=tmpdir, model_name="mock-test", model_digest="sha256:arm_test")


def test_all_arms_instantiate(mock_backend):
    for arm_id in ["A0", "A", "A+", "B", "C", "B_plain"]:
        arm = get_arm(arm_id, backend=mock_backend, config={"evidence_token_budget": 1024})
        assert arm.arm_id in ["A0", "A", "A+", "B", "C", "B_plain"]


def test_arm_a0_closed_book(mock_backend):
    arm_a0 = get_arm("A0", backend=mock_backend)
    res = arm_a0.answer("q1", "What is a CrashLoopBackOff in Kubernetes?")
    assert res.arm_id == "A0"
    assert res.evidence_tokens == 0
    assert res.nav_tokens == 0
    assert len(res.cited_source_ids) == 0


def test_arm_b_counts_nav_tokens(mock_backend):
    arm_b = get_arm("B", backend=mock_backend)
    res = arm_b.answer("q2", "What is a CrashLoopBackOff in Kubernetes?")
    assert res.arm_id == "B"
    assert res.nav_tokens > 0  # Nav tokens must be tracked
    assert res.total_tokens >= res.nav_tokens
    assert len(res.cited_source_ids) > 0


def test_abstention_on_unanswerable(mock_backend):
    for arm_id in ["A0", "A", "A+", "B", "C", "B_plain"]:
        arm = get_arm(arm_id, backend=mock_backend)
        res = arm.answer("q_unans", "Quantum teleportation endpoint setup? (unanswerable)")
        assert "cannot answer" in res.answer.lower() or "not have sufficient information" in res.answer.lower()
