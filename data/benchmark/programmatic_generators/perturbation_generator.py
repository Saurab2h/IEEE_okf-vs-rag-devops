#!/usr/bin/env python3
"""
perturbation_generator.py — Generates unanswerable benchmark items via controlled perturbations.

Takes answerable Tier 1 source items and applies one of four perturbation templates:
  1. CONCEPT_DELETE    — removes the key concept from the question
  2. NEGATE_CONDITION  — negates a key condition (e.g. "when X fails" → "when X succeeds")
  3. VERSION_FICTITIOUS — substitutes a real version for a fictitious one (e.g. 1.31 → 1.99)
  4. ENTITY_SUBSTITUTE — replaces a real Kubernetes/Docker entity with a nonsensical one

Each perturbation produces an item with:
  - construction = "perturbation"
  - question_type = "unanswerable"
  - category = "unanswerable"
  - required_claims = []  (gold by construction: no valid answer exists)
  - programmatic_generator = "PerturbationGenerator"

Pre-registered: deletion-derived probes (n≥15 events) live in the change set, NOT here.
These 20 perturbation items form the unanswerable slice of the static benchmark.
"""

import copy
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# Allow running from project root
_PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from data.benchmark.programmatic_generators.generator_base import (
    GeneratorBase,
    VALID_CATEGORIES,
)


# ---- Perturbation templates -------------------------------------------------

FICTITIOUS_VERSIONS = ["1.99", "2.47", "1.00-alpha", "v99.0", "k8s-9.9"]
FICTITIOUS_ENTITIES = [
    "quantum-mesh-controller",
    "hypervisor-sidecar",
    "astral-pod-scheduler",
    "neural-etcd",
    "spectral-daemonset",
]

PERTURBATION_TYPES = ["CONCEPT_DELETE", "NEGATE_CONDITION", "VERSION_FICTITIOUS", "ENTITY_SUBSTITUTE"]


def _concept_delete(question: str) -> str:
    """Remove the first noun phrase (concept) from the question."""
    # Strip a leading "What is", "How do you", "How does", "Why does" phrase
    q = re.sub(
        r"^(what\s+(is|are|does)|how\s+(do\s+you|does|can\s+you)|why\s+(does|is|are))\s+",
        "What is ",
        question,
        flags=re.IGNORECASE,
    )
    # Replace first technical word (camelCase or hyphenated) with a placeholder
    q = re.sub(r"\b([A-Z][a-z]+[A-Z]\w+|[a-z]+-[a-z]+)\b", "an unspecified mechanism", q, count=1)
    if q == question:
        # Fallback: prepend "In a hypothetical system without documentation,"
        q = "In a hypothetical system where no documentation exists, " + question[0].lower() + question[1:]
    return q


def _negate_condition(question: str) -> str:
    """Negate a key conditional clause."""
    negations = [
        (r"\bwhen\b", "when it does not"),
        (r"\bif\b", "if it does not"),
        (r"\bfails\b", "succeeds"),
        (r"\bcrashes\b", "is fully healthy"),
        (r"\bpending\b", "in a Running state"),
        (r"\bOOMKilled\b", "in a Completed state"),
    ]
    for pattern, replacement in negations:
        new_q, n = re.subn(pattern, replacement, question, count=1, flags=re.IGNORECASE)
        if n > 0:
            return new_q
    # Fallback: add "without any failure"
    return question.rstrip("?") + " without any observable failure condition?"


def _version_fictitious(question: str, fictitious_version: str) -> str:
    """Replace a real version specifier with a fictitious one."""
    q = re.sub(r"\bv?1\.\d{2}\b", fictitious_version, question, count=1, flags=re.IGNORECASE)
    q = re.sub(r"\bv?24\.\d\b", fictitious_version, q, count=1, flags=re.IGNORECASE)
    if q == question:
        # Inject fictitious version if no version found
        q = question.rstrip("?") + f" in Kubernetes {fictitious_version}?"
    return q


def _entity_substitute(question: str, fictitious_entity: str) -> str:
    """Replace a real K8s/Docker entity with a nonsensical one."""
    entities = [
        "Deployment", "Pod", "Service", "ReplicaSet", "StatefulSet", "DaemonSet",
        "ConfigMap", "Secret", "Ingress", "HorizontalPodAutoscaler",
        "container", "image", "namespace", "node",
    ]
    for entity in entities:
        if entity.lower() in question.lower():
            q = re.sub(re.escape(entity), fictitious_entity, question, count=1, flags=re.IGNORECASE)
            if q != question:
                return q
    # Fallback: substitute "Kubernetes" or "Docker"
    q = re.sub(r"\bKubernetes\b", fictitious_entity, question, count=1)
    if q != question:
        return q
    return question.rstrip("?") + f" using a {fictitious_entity}?"


class PerturbationGenerator(GeneratorBase):
    """
    Generates unanswerable items by perturbing answerable source items.
    Gold standard: empty required_claims (unanswerable by construction).
    """

    generator_name = "PerturbationGenerator"

    def __init__(self, seed: int = 42):
        super().__init__(seed=seed)
        self._fictitious_versions = FICTITIOUS_VERSIONS[:]
        self._fictitious_entities = FICTITIOUS_ENTITIES[:]

    def generate_batch(self, source_items: List[Dict[str, Any]], n: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Generate perturbation-based unanswerable items from source answerable items.

        Args:
            source_items: List of answerable items (from pilot or Tier 1 natural set).
            n: Maximum number of perturbation items to produce (None = all).

        Returns:
            List of unanswerable items conforming to schema.
        """
        if n is None:
            n = len(source_items)

        self._rng.shuffle(source_items)
        selected = source_items[:n]

        batch = []
        for i, src in enumerate(selected):
            ptype = PERTURBATION_TYPES[i % len(PERTURBATION_TYPES)]
            item = self._apply_perturbation(src, ptype, seq=i + 1)
            batch.append(item)

        return batch

    def _apply_perturbation(self, src: Dict[str, Any], ptype: str, seq: int) -> Dict[str, Any]:
        orig_q = src.get("question_text", "")
        fv = self._rng.choice(self._fictitious_versions)
        fe = self._rng.choice(self._fictitious_entities)

        if ptype == "CONCEPT_DELETE":
            new_q = _concept_delete(orig_q)
        elif ptype == "NEGATE_CONDITION":
            new_q = _negate_condition(orig_q)
        elif ptype == "VERSION_FICTITIOUS":
            new_q = _version_fictitious(orig_q, fv)
        elif ptype == "ENTITY_SUBSTITUTE":
            new_q = _entity_substitute(orig_q, fe)
        else:
            new_q = orig_q

        item = {
            "item_id": self._make_item_id("test", "unanswerable", seq),
            "tier": 2,
            "category": "unanswerable",
            "question_text": new_q,
            "question_type": "unanswerable",
            "difficulty": src.get("difficulty", 2),
            "required_claims": [],   # gold by construction: no valid answer
            "source_passage_ids": [],
            "applicable_versions": src.get("applicable_versions", []),
            "valid_from": src.get("valid_from", ""),
            "valid_to": src.get("valid_to", None),
            "annotator_id": "PROGRAMMATIC",
            "adjudicator_id": None,
            "adjudication_notes": f"Programmatic perturbation of {src.get('item_id','?')} via {ptype}",
            "kappa_flag": False,
            "change_event_ids": [],
            "construction": "perturbation",
            "programmatic_generator": self.generator_name,
            "_perturbation_type": ptype,
            "_source_item_id": src.get("item_id", ""),
            "_original_question": orig_q,
        }
        return item

    def validate_item(self, item: Dict[str, Any]) -> List[str]:
        """Validate perturbation-specific constraints."""
        errors = []
        iid = item.get("item_id", "<unknown>")

        if item.get("question_type") != "unanswerable":
            errors.append(f"[{iid}] Perturbation items must have question_type='unanswerable'")

        if item.get("required_claims", []) != []:
            errors.append(f"[{iid}] Perturbation items must have required_claims=[] (empty)")

        orig_q = item.get("_original_question", "")
        new_q = item.get("question_text", "")
        if new_q == orig_q:
            errors.append(f"[{iid}] Perturbation did not change the question text")

        if item.get("construction") != "perturbation":
            errors.append(f"[{iid}] construction must be 'perturbation'")

        return errors
