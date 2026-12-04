"""
Documentation Change Engine and Revert Logic.
Simulates documentation evolution (add, modify, delete, contradict, version) across refresh policies.
"""

from src.changes.engine import ChangeEngine, ChangeEvent
from src.changes.revert import ChangeReverter

__all__ = ["ChangeEngine", "ChangeEvent", "ChangeReverter"]
