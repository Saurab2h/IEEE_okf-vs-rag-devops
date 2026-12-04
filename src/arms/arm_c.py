"""
Arm C: Hybrid OKF + Vector Retrieval
Dense vector retrieval over OKF compiled concept files.
Combines structured concept representation with vector similarity access.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm
from src.arms.retriever import HybridOKFRetriever


class ArmC(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="C", backend=backend, config=config)
        self.top_k = self.config.get("top_k", 4)
        self.retriever = HybridOKFRetriever(bundle_dir="data/okf_bundle", top_k=self.top_k)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        evidence_text, cited_ids, evidence_tokens = self.retriever.retrieve(
            query=question,
            budget_tokens=self.evidence_token_budget,
        )
        return evidence_text, cited_ids, 0
