"""
Arm A+: Effort-Matched RAG
LLM-enriched chunks (title, summary, keyphrases prepended) matching the offline compilation
budget of the OKF bundle. Dense vector retrieval over enriched chunks.
Primary confirmatory comparator against Arm B and Arm C.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm
from src.arms.retriever import EnrichedChunkVectorRetriever


class ArmAPlus(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="A+", backend=backend, config=config)
        self.top_k = self.config.get("top_k", 4)
        self.retriever = EnrichedChunkVectorRetriever(top_k=self.top_k)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        evidence_text, cited_ids, evidence_tokens = self.retriever.retrieve(
            query=question,
            budget_tokens=self.evidence_token_budget,
        )
        return evidence_text, cited_ids, 0
