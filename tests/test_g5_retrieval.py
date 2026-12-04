"""
Integration tests for Gate G5: Real Retrieval and Knowledge Access across all arms.
Demonstrates genuine retrieval on unseen development items, verifying distinct arm behaviors,
budget accounting, and retrieval metrics.
"""

import tempfile
import pytest
from src.arms import get_arm
from src.arms.backend import MockBackend
from src.arms.retriever import (
    CorpusStore,
    RawChunkVectorRetriever,
    EnrichedChunkVectorRetriever,
    OKFIndexNavigator,
    PlainMarkdownNavigator,
    HybridOKFRetriever,
)
from src.eval.retrieval_metrics import calculate_retrieval_metrics, calculate_citation_fidelity


@pytest.fixture
def mock_backend():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield MockBackend(cache_dir=tmpdir, model_name="mock-retrieval-test")


def test_arm_a_real_vector_retrieval(mock_backend):
    """Arm A performs real vector retrieval over raw corpus chunks."""
    arm_a = get_arm("A", backend=mock_backend)
    # Question from dev-fct-001
    question = "What is the default grace period (in seconds) Kubernetes waits before forcefully terminating a pod?"
    res = arm_a.answer("dev-fct-001", question)
    
    assert res.arm_id == "A"
    assert len(res.retrieved_source_ids) > 0
    assert len(res.cited_source_ids) > 0
    assert res.nav_tokens == 0
    # Must retrieve pod-related chunks
    assert any("k8s-pod" in cid for cid in res.retrieved_source_ids)


def test_arm_a_plus_enriched_retrieval(mock_backend):
    """Arm A+ retrieves from enriched representations with prepended title and metadata."""
    arm_a_plus = get_arm("A+", backend=mock_backend)
    question = "What Docker instruction sets the working directory for subsequent instructions?"
    res = arm_a_plus.answer("dev-fct-002", question)

    assert res.arm_id == "A+"
    assert len(res.retrieved_source_ids) > 0
    assert "Effort-Matched Enriched" in res.evidence_text
    assert res.nav_tokens == 0


def test_arm_b_index_navigation(mock_backend):
    """Arm B navigates hierarchical index.md without vector embeddings, charging nav_tokens."""
    arm_b = get_arm("B", backend=mock_backend)
    question = "How do you roll back a Kubernetes deployment to the previous revision?"
    res = arm_b.answer("dev-mhp-001", question)

    assert res.arm_id == "B"
    assert res.nav_tokens > 0  # Must incur navigation token cost
    assert "OKF Index-Navigated Concept" in res.evidence_text
    assert len(res.cited_source_ids) > 0


def test_arm_b_plain_markdown_navigation(mock_backend):
    """Arm B-plain navigates plain markdown concepts without OKF frontmatter."""
    arm_b_plain = get_arm("B_plain", backend=mock_backend)
    question = "Docker Compose services status inspection command"
    res = arm_b_plain.answer("dev-prc-001", question)

    assert res.arm_id == "B_plain"
    assert res.nav_tokens > 0
    assert "Plain Markdown Concept" in res.evidence_text


def test_arm_c_hybrid_vector_retrieval(mock_backend):
    """Arm C retrieves OKF concepts via dense vector similarity with nav_tokens == 0."""
    arm_c = get_arm("C", backend=mock_backend)
    question = "What is the default grace period Kubernetes waits before forcefully terminating a pod?"
    res = arm_c.answer("dev-fct-001", question)

    assert res.arm_id == "C"
    assert res.nav_tokens == 0
    assert ".okf.md" in res.evidence_text
    assert len(res.retrieved_source_ids) > 0


def test_retrieval_quality_metrics_calculation():
    """Verify standalone retrieval metrics: Hit@1, Hit@4, MRR, Passage Recall, Citation Fidelity."""
    gold = ["k8s-pod-002_c0047", "k8s-pod-002_c0048"]
    retrieved = ["k8s-pod-002_c0047", "docker-storage-001_c0001", "k8s-deploy-001_c0005", "k8s-pod-002_c0048"]
    
    m = calculate_retrieval_metrics(retrieved, gold, top_k=4)
    assert m["hit_at_1"] == 1.0
    assert m["hit_at_k"] == 1.0
    assert m["mrr"] == 1.0
    assert m["passage_recall"] == 1.0

    # Test partial recall
    retrieved_partial = ["docker-storage-001_c0001", "k8s-pod-002_c0047"]
    m_part = calculate_retrieval_metrics(retrieved_partial, gold, top_k=4)
    assert m_part["hit_at_1"] == 0.0
    assert m_part["hit_at_k"] == 1.0
    assert m_part["mrr"] == 0.5
    assert m_part["passage_recall"] == 0.5

    # Citation fidelity
    fidelity_high = calculate_citation_fidelity(["k8s-pod-002_c0047"], retrieved)
    assert fidelity_high == 1.0
    fidelity_hallucinated = calculate_citation_fidelity(["k8s-pod-002_c0047", "fake_chunk_c9999"], retrieved)
    assert fidelity_hallucinated == 0.5
