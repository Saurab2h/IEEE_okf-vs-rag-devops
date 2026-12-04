"""
Judge pipeline for assessing whether generated answers entail required gold claims.
Supports MockJudge (for fast unit testing and dev runs) and LLMJudge (secondary model judge).
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Tuple


JUDGE_PROMPT_TEMPLATE = """You are an objective software engineering evaluator.
Evaluate whether the PREDICTED ANSWER contains and entails the REQUIRED CLAIM.

### QUESTION:
{question}

### REQUIRED GOLD CLAIM:
{claim}

### PREDICTED ANSWER:
{predicted_answer}

### VERDICT (ENTAILS or DOES_NOT_ENTAIL):"""


class BaseJudge(ABC):
    @abstractmethod
    def evaluate_claim(self, question: str, claim: str, predicted_answer: str) -> bool:
        """Return True if predicted_answer entails the required claim."""
        pass


class MockJudge(BaseJudge):
    """Heuristic / keyword-based judge for dev dry-runs and fast deterministic testing."""
    def evaluate_claim(self, question: str, claim: str, predicted_answer: str) -> bool:
        if not predicted_answer:
            return False

        # Clean claim of draft prefixes
        clean_claim = claim
        for prefix in ["DRAFT:", "DRAFT [UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED]:"]:
            if clean_claim.startswith(prefix):
                clean_claim = clean_claim[len(prefix):].strip()

        claim_words = set(w.lower() for w in clean_claim.split() if len(w) > 3)
        answer_words = set(w.lower() for w in predicted_answer.split())

        if not claim_words:
            return True

        overlap = len(claim_words.intersection(answer_words))
        return (overlap / len(claim_words)) >= 0.40


class LLMJudge(BaseJudge):
    """Secondary LLM Judge (e.g. Mistral:7b) via LLMBackend."""
    def __init__(self, backend):
        self.backend = backend

    def evaluate_claim(self, question: str, claim: str, predicted_answer: str) -> bool:
        prompt = JUDGE_PROMPT_TEMPLATE.format(
            question=question,
            claim=claim,
            predicted_answer=predicted_answer,
        )
        res = self.backend.generate(
            prompt=prompt,
            params={"max_tokens": 10, "temperature": 0.0, "seed": 42},
        )
        return "ENTAILS" in res.text.upper() and "DOES_NOT_ENTAIL" not in res.text.upper()
