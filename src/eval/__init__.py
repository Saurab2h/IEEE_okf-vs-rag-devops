"""
Evaluation and Judging Pipeline.
Metrics: Claim Entailment (P/R/F1), Citation Precision/Recall, Abstention & Over-refusal.
"""

from src.eval.metrics import EvaluationMetrics, calculate_claim_entailment
from src.eval.judge import BaseJudge, MockJudge, LLMJudge
from src.eval.harness import EvaluationHarness

__all__ = [
    "EvaluationMetrics",
    "calculate_claim_entailment",
    "BaseJudge",
    "MockJudge",
    "LLMJudge",
    "EvaluationHarness",
]
