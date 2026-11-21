"""
Arm A0: Closed-Book Control
Parametric memory only. No retrieval, evidence slot is None, evidence tokens = 0.
Used as sanity baseline and pre-training contamination detector.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm


class ArmA0(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="A0", backend=backend, config=config)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        # Closed-book: zero external evidence
        return "None", [], 0
