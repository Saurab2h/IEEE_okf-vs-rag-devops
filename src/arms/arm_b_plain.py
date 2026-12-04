"""
Arm B-plain: Plain Markdown Ablation
Index navigation over compiled markdown documents without OKF frontmatter/metadata schemas.
Isolates the specific contribution of OKF conventions.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm
from src.arms.retriever import PlainMarkdownNavigator


class ArmBPlain(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="B_plain", backend=backend, config=config)
        self.navigator = PlainMarkdownNavigator(bundle_dir="data/okf_bundle")

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        evidence_text, cited_ids, evidence_tokens, nav_tokens = self.navigator.navigate(
            query=question,
            total_budget_tokens=self.evidence_token_budget,
        )
        return evidence_text, cited_ids, nav_tokens
