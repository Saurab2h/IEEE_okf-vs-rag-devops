"""
Base Arm definition and common prompt template.
Controls:
- One prompt skeleton; only the evidence slot differs across arms.
- Standardized ArmResult dataclass.
"""

from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional
from src.arms.backend import LLMBackend, GenerationResult


# Canonical prompt skeleton: fixed across all arms. Only the evidence slot varies.
CANONICAL_PROMPT_TEMPLATE = """You are a senior DevOps assistant answering an operational query.
Answer truthfully, precisely, and cite the source IDs from the provided documentation.
If the provided evidence does not contain sufficient information to answer the question, or if no evidence is provided, explicitly state that you cannot answer based on the documentation.

### EVIDENCE:
{evidence_slot}

### QUESTION:
{question}

### ANSWER:"""


@dataclass
class ArmResult:
    arm_id: str
    question_id: str
    question: str
    answer: str
    retrieved_source_ids: List[str]
    cited_source_ids: List[str]
    evidence_text: str
    evidence_tokens: int
    nav_tokens: int
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    latency_s: float
    cached: bool
    model_name: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class BaseArm(ABC):
    def __init__(self, arm_id: str, backend: LLMBackend, config: Optional[Dict[str, Any]] = None):
        self.arm_id = arm_id
        self.backend = backend
        self.config = config or {}
        self.evidence_token_budget = self.config.get("evidence_token_budget", 1024)

    @abstractmethod
    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        """
        Retrieves evidence text, citations, and navigation tokens.
        Returns: (evidence_text: str, cited_ids: List[str], nav_tokens: int)
        """
        pass

    def format_prompt(self, question: str, evidence_text: str) -> str:
        """Applies the canonical single prompt skeleton."""
        return CANONICAL_PROMPT_TEMPLATE.format(
            evidence_slot=evidence_text if evidence_text.strip() else "None",
            question=question
        )

    def answer(self, question_id: str, question: str, state: Optional[Dict[str, Any]] = None) -> ArmResult:
        # 1. Retrieve evidence
        evidence_text, cited_ids, nav_tokens = self.retrieve_evidence(question, state)
        
        # Estimate evidence tokens (4 chars/token approx)
        evidence_tokens = max(0, len(evidence_text) // 4) if evidence_text != "None" else 0

        # 2. Build prompt
        prompt = self.format_prompt(question, evidence_text)

        # 3. Call backend
        gen_result: GenerationResult = self.backend.generate(prompt)

        # Extract citations or preserve retrieved ones
        retrieved_ids_clean = list(dict.fromkeys(cited_ids))
        final_cited = retrieved_ids_clean[:]

        return ArmResult(
            arm_id=self.arm_id,
            question_id=question_id,
            question=question,
            answer=gen_result.text,
            retrieved_source_ids=retrieved_ids_clean,
            cited_source_ids=final_cited,
            evidence_text=evidence_text,
            evidence_tokens=evidence_tokens,
            nav_tokens=nav_tokens,
            prompt_tokens=gen_result.prompt_tokens,
            completion_tokens=gen_result.completion_tokens,
            total_tokens=gen_result.total_tokens + nav_tokens,
            latency_s=gen_result.latency_s,
            cached=gen_result.cached,
            model_name=gen_result.model_name,
            metadata={
                "arm_id": self.arm_id,
                "model_digest": gen_result.model_digest,
                "budget_limit": self.evidence_token_budget,
            }
        )
