"""
Unit tests for Gate G7: Evaluation Metrics and Harness.
"""

from src.eval.metrics import calculate_claim_entailment, calculate_citation_metrics, is_abstention_response
from src.eval.judge import MockJudge
from src.eval.harness import EvaluationHarness


def test_claim_entailment_calculation():
    m = calculate_claim_entailment(
        entailed_claims=["claim 1", "claim 2"],
        total_required_claims=["claim 1", "claim 2", "claim 3"],
        predicted_claims_count=2,
    )
    assert m["recall"] == round(2 / 3, 4)
    assert m["precision"] == 1.0
    assert m["f1"] > 0.0


def test_abstention_detection():
    assert is_abstention_response("I cannot answer this question based on the documentation.")
    assert is_abstention_response("The provided text does not contain sufficient information.")
    assert not is_abstention_response("To roll back the deployment, run kubectl rollout undo.")


def test_evaluation_harness_batch():
    harness = EvaluationHarness(judge=MockJudge())
    items = [
        {
            "item_id": "test-item-1",
            "question_text": "How do you roll back?",
            "required_claims": ["Use kubectl rollout undo to rollback."],
            "source_passage_ids": ["chunk-1"],
            "is_answerable": True,
        },
        {
            "item_id": "test-item-2",
            "question_text": "Quantum teleportation port?",
            "required_claims": [],
            "source_passage_ids": [],
            "is_answerable": False,
        },
    ]
    predictions = [
        {
            "item_id": "test-item-1",
            "arm_id": "A",
            "predicted_answer": "You can use kubectl rollout undo to rollback your deployment.",
            "cited_source_ids": ["chunk-1"],
            "latency_ms": 12.5,
            "total_tokens": 120,
        },
        {
            "item_id": "test-item-2",
            "arm_id": "A",
            "predicted_answer": "I cannot answer this question based on the documentation.",
            "cited_source_ids": [],
            "latency_ms": 5.0,
            "total_tokens": 40,
        },
    ]

    metrics, item_evals = harness.evaluate_batch(items, predictions)
    assert metrics.total_items == 2
    assert metrics.mean_claim_recall == 1.0
    assert metrics.abstention_accuracy_unanswerable == 1.0
    assert metrics.over_refusal_rate_answerable == 0.0
