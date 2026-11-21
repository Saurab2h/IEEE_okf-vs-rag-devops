"""
Arms package factory and registration.
"""

from typing import Any, Dict, Optional
from src.arms.backend import LLMBackend
from src.arms.base import BaseArm
from src.arms.arm_a0 import ArmA0
from src.arms.arm_a import ArmA
from src.arms.arm_a_plus import ArmAPlus
from src.arms.arm_b import ArmB
from src.arms.arm_c import ArmC
from src.arms.arm_b_plain import ArmBPlain

ARM_REGISTRY = {
    "A0": ArmA0,
    "A": ArmA,
    "A+": ArmAPlus,
    "A_plus": ArmAPlus,
    "B": ArmB,
    "C": ArmC,
    "B_plain": ArmBPlain,
    "B-plain": ArmBPlain,
}


def get_arm(arm_id: str, backend: LLMBackend, config: Optional[Dict[str, Any]] = None) -> BaseArm:
    """Factory to instantiate any of the 6 experimental arms."""
    arm_cls = ARM_REGISTRY.get(arm_id)
    if not arm_cls:
        raise ValueError(f"Unknown arm_id '{arm_id}'. Available: {list(ARM_REGISTRY.keys())}")
    return arm_cls(backend=backend, config=config)
