"""
Evaluation Harness: Coordinates running arms, judging answers, and producing run evaluation reports.
"""

from typing import Any, Dict, List, Optional, Tuple
from src.eval.metrics import (
    ItemEvaluationResult,
    EvaluationMetrics,
    calculate_claim_entailment,
    calculate_citation_metrics,
    is_abstention_response,
)
from src.eval.judge import BaseJudge, MockJudge


class EvaluationHarness:
    def __init__(self, judge: Optional[BaseJudge] = None):
        self.judge = judge or MockJudge()

    def evaluate_item(
        self,
        item: Dict[str, Any],
        prediction: Dict[str, Any],
    ) -> ItemEvaluationResult:
        """Evaluate a single prediction against gold benchmark item."""
        predicted_ans = prediction.get("predicted_answer", "")
        question = item.get("question_text", item.get("question", ""))
        gold_claims = item.get("required_claims", [])
        gold_passages = item.get("source_passage_ids", [])
        cited_ids = prediction.get("cited_source_ids", [])
        is_answerable = item.get("is_answerable", item.get("category") != "unanswerable")

        abstained = is_abstention_response(predicted_ans)

        # Entailment
        entailed = []
        if not abstained and is_answerable:
            for claim in gold_claims:
                if self.judge.evaluate_claim(question, claim, predicted_ans):
                    entailed.append(claim)

        claim_metrics = calculate_claim_entailment(
            entailed_claims=entailed,
            total_required_claims=gold_claims,
            predicted_claims_count=len(gold_claims) if entailed else 1,
        )

        citation_metrics = calculate_citation_metrics(
            cited_ids=cited_ids,
            gold_passage_ids=gold_passages,
        )

        return ItemEvaluationResult(
            item_id=item["item_id"],
            arm_id=prediction.get("arm_id", "unknown"),
            is_answerable=is_answerable,
            abstained=abstained,
            claim_precision=claim_metrics["precision"],
            claim_recall=claim_metrics["recall"],
            claim_f1=claim_metrics["f1"],
            citation_precision=citation_metrics["precision"],
            citation_recall=citation_metrics["recall"],
            citation_f1=citation_metrics["f1"],
            latency_ms=prediction.get("latency_ms", 0.0),
            total_tokens=prediction.get("total_tokens", 0),
        )

    def evaluate_batch(
        self,
        items: List[Dict[str, Any]],
        predictions: List[Dict[str, Any]],
    ) -> Tuple[EvaluationMetrics, List[ItemEvaluationResult]]:
        """Evaluate a full batch of items and aggregate metrics."""
        pred_map = {p["item_id"]: p for p in predictions}
        item_results = []

        unans_correct_abstentions = 0
        unans_total = 0
        ans_over_refusals = 0
        ans_total = 0

        for it in items:
            iid = it["item_id"]
            if iid not in pred_map:
                continue
            res = self.evaluate_item(it, pred_map[iid])
            item_results.append(res)

            if not res.is_answerable:
                unans_total += 1
                if res.abstained:
                    unans_correct_abstentions += 1
            else:
                ans_total += 1
                if res.abstained:
                    ans_over_refusals += 1

        n = len(item_results)
        if n == 0:
            agg = EvaluationMetrics(
                total_items=0, mean_claim_recall=0.0, mean_claim_precision=0.0,
                mean_claim_f1=0.0, mean_citation_f1=0.0,
                abstention_accuracy_unanswerable=0.0, over_refusal_rate_answerable=0.0,
                mean_latency_ms=0.0, mean_total_tokens=0.0,
            )
            return agg, item_results

        # Only evaluate claim recall over answerable items
        ans_results = [r for r in item_results if r.is_answerable]
        n_ans = len(ans_results) or 1

        agg = EvaluationMetrics(
            total_items=n,
            mean_claim_recall=round(sum(r.claim_recall for r in ans_results) / n_ans, 4),
            mean_claim_precision=round(sum(r.claim_precision for r in ans_results) / n_ans, 4),
            mean_claim_f1=round(sum(r.claim_f1 for r in ans_results) / n_ans, 4),
            mean_citation_f1=round(sum(r.citation_f1 for r in item_results) / n, 4),
            abstention_accuracy_unanswerable=round(unans_correct_abstentions / max(unans_total, 1), 4),
            over_refusal_rate_answerable=round(ans_over_refusals / max(ans_total, 1), 4),
            mean_latency_ms=round(sum(r.latency_ms for r in item_results) / n, 2),
            mean_total_tokens=round(sum(r.total_tokens for r in item_results) / n, 1),
        )
        return agg, item_results
