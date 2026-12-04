"""
Arm Pipeline: Orchestrates running experimental arms over benchmark item batches.
Supports dev dry-runs, real retrieval quality measurement, and token cost tracking.
"""

import time
import json
from pathlib import Path
from typing import Any, Dict, List, Optional
from src.arms import get_arm
from src.arms.base import ArmResult, BaseArm
from src.eval.retrieval_metrics import calculate_retrieval_metrics, calculate_citation_fidelity


class ArmPipeline:
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        self.backend = backend
        self.config = config or {}

    def run_arm_on_items(
        self,
        arm_id: str,
        items: List[Dict[str, Any]],
        state: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """Run a single arm on a list of benchmark items with real retrieval tracking."""
        arm = get_arm(arm_id, backend=self.backend, config=self.config)
        results = []

        for item in items:
            item_id = item["item_id"]
            question = item.get("question_text", item.get("question", ""))
            gold_passages = item.get("source_passage_ids", [])
            
            t0 = time.perf_counter()
            arm_res: ArmResult = arm.answer(question_id=item_id, question=question, state=state)
            latency_ms = (time.perf_counter() - t0) * 1000.0

            # Standalone retrieval metrics
            ret_metrics = calculate_retrieval_metrics(
                retrieved_ids=arm_res.retrieved_source_ids,
                gold_passage_ids=gold_passages,
                top_k=4,
            )
            citation_fidelity = calculate_citation_fidelity(
                cited_ids=arm_res.cited_source_ids,
                retrieved_ids=arm_res.retrieved_source_ids,
            )

            res_dict = {
                "item_id": item_id,
                "arm_id": arm_res.arm_id,
                "question": question,
                "predicted_answer": arm_res.answer,
                "retrieved_source_ids": arm_res.retrieved_source_ids,
                "cited_source_ids": arm_res.cited_source_ids,
                "evidence_tokens": arm_res.evidence_tokens,
                "nav_tokens": arm_res.nav_tokens,
                "prompt_tokens": arm_res.prompt_tokens,
                "completion_tokens": arm_res.completion_tokens,
                "total_tokens": arm_res.total_tokens,
                "latency_ms": round(latency_ms, 2),
                "gold_claims": item.get("required_claims", []),
                "gold_source_passage_ids": gold_passages,
                "category": item.get("category", "unknown"),
                "is_answerable": item.get("is_answerable", item.get("category") != "unanswerable"),
                "retrieval_metrics": ret_metrics,
                "citation_fidelity": citation_fidelity,
            }
            results.append(res_dict)

        return results

    def run_all_arms_on_items(
        self,
        arm_ids: List[str],
        items: List[Dict[str, Any]],
        state: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Run multiple arms across benchmark items."""
        all_results = {}
        for aid in arm_ids:
            all_results[aid] = self.run_arm_on_items(aid, items, state=state)
        return all_results
