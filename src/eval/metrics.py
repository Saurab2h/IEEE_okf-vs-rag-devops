"""
Evaluation metrics for benchmarking DevOps assistant arms.
Implements:
- Claim Entailment Precision, Recall, and F1 (RQ1, RQ2)
- Citation Precision, Recall, and Citation F1 (RQ4)
- Abstention Accuracy on Unanswerable items (RQ5a)
- Over-refusal Rate on Answerable items (RQ5c)
"""

from dataclasses import dataclass
from typing import Dict, List, Set, Any


@dataclass
class ItemEvaluationResult:
    item_id: str
    arm_id: str
    is_answerable: bool
    abstained: bool
    claim_precision: float
    claim_recall: float
    claim_f1: float
    citation_precision: float
    citation_recall: float
    citation_f1: float
    latency_ms: float
    total_tokens: int


def is_abstention_response(text: str) -> bool:
    """Detect whether model explicitly stated insufficient information / abstained."""
    lowered = text.lower()
    markers = [
        "cannot answer",
        "can not answer",
        "does not contain sufficient information",
        "do not have sufficient information",
        "not enough information",
        "insufficient information",
        "documentation does not mention",
        "unanswerable based on the",
        "unable to answer",
        "none provided",
    ]
    return any(m in lowered for m in markers)


def calculate_claim_entailment(
    entailed_claims: List[str],
    total_required_claims: List[str],
    predicted_claims_count: int,
) -> Dict[str, float]:
    """Calculate claim precision, recall, and F1."""
    num_entailed = len(entailed_claims)
    num_gold = len(total_required_claims)

    if num_gold == 0:
        return {"precision": 1.0, "recall": 1.0, "f1": 1.0}

    recall = num_entailed / num_gold
    precision = num_entailed / max(predicted_claims_count, 1) if predicted_claims_count > 0 else 0.0

    if precision + recall > 0:
        f1 = (2 * precision * recall) / (precision + recall)
    else:
        f1 = 0.0

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }


def calculate_citation_metrics(
    cited_ids: List[str],
    gold_passage_ids: List[str],
) -> Dict[str, float]:
    """Calculate citation precision, recall, and F1."""
    cited_set: Set[str] = set(cited_ids)
    gold_set: Set[str] = set(gold_passage_ids)

    if not gold_set:
        return {"precision": 1.0, "recall": 1.0, "f1": 1.0}
    if not cited_set:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

    correct_citations = cited_set.intersection(gold_set)
    precision = len(correct_citations) / len(cited_set)
    recall = len(correct_citations) / len(gold_set)

    if precision + recall > 0:
        f1 = (2 * precision * recall) / (precision + recall)
    else:
        f1 = 0.0

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }


@dataclass
class EvaluationMetrics:
    total_items: int
    mean_claim_recall: float
    mean_claim_precision: float
    mean_claim_f1: float
    mean_citation_f1: float
    abstention_accuracy_unanswerable: float  # RQ5a
    over_refusal_rate_answerable: float     # RQ5c
    mean_latency_ms: float
    mean_total_tokens: float
