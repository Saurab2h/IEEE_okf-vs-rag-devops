#!/usr/bin/env python3
"""
generator_base.py — Abstract base class for all programmatic benchmark item generators.

All Tier 2 programmatic generators must subclass GeneratorBase and implement:
  - generate_batch(n: int) -> List[dict]
  - validate_item(item: dict) -> List[str]   (returns list of error strings)

The zero-tolerance spot-check rule (pre-registered §4.4):
  If ANY error is found in the 10% spot-check sample, the entire batch is REJECTED.
  The generator must be debugged, unit tests updated, and the batch regenerated.
  A 20% expanded spot-check is then required before any item can be frozen.

See data/benchmark/programmatic_generators/README.md for the full contract.
"""

import abc
import hashlib
import json
import os
import random
import sys
from datetime import date
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# Schema constants (must stay in sync with data/benchmark/schema.json)
# ---------------------------------------------------------------------------

VALID_TIERS = {1, 2}
VALID_CATEGORIES = {"factual", "procedural", "diagnostic", "multi_hop", "unanswerable"}
VALID_QUESTION_TYPES = {"answerable", "unanswerable"}
VALID_DIFFICULTIES = {1, 2, 3}
VALID_CONSTRUCTIONS = {"natural", "programmatic", "perturbation"}


class SchemaValidationError(Exception):
    """Raised when a generated item fails schema validation."""


class BatchRejectedError(Exception):
    """Raised when the spot-check finds >= 1 error (zero-tolerance rule)."""


class GeneratorBase(abc.ABC):
    """
    Abstract base class for programmatic benchmark item generators.

    Subclasses must implement:
      - generate_batch(n)
      - validate_item(item)
      - generator_name (class attribute)

    The base class provides:
      - run_spot_check(batch, spot_check_fraction)
      - save_batch(batch, output_path)
      - _make_item_id(set_prefix, category, seq)
    """

    # Must be overridden in each subclass; used as programmatic_generator value.
    generator_name: str = "GeneratorBase"

    def __init__(self, seed: int = 42):
        self.seed = seed
        self._rng = random.Random(seed)

    # ------------------------------------------------------------------
    # Abstract interface
    # ------------------------------------------------------------------

    @abc.abstractmethod
    def generate_batch(self, n: int) -> List[Dict[str, Any]]:
        """
        Generate n benchmark items.

        Returns a list of dicts conforming to data/benchmark/schema.json.
        Each item must have:
          - tier=2 (programmatic)
          - programmatic_generator=self.generator_name
          - all required schema fields populated
          - required_claims grounded in official documentation (gold by construction)
        """
        raise NotImplementedError

    @abc.abstractmethod
    def validate_item(self, item: Dict[str, Any]) -> List[str]:
        """
        Validate a single generated item beyond the base schema check.
        Returns a list of error strings. Empty list = valid.

        Subclasses should:
          - Check domain-specific constraints (e.g., valid version strings)
          - Verify that required_claims are non-trivial (not empty strings)
          - Check that source_passage_ids reference known chunk IDs
        """
        raise NotImplementedError

    # ------------------------------------------------------------------
    # Base schema validation (applied to ALL generated items)
    # ------------------------------------------------------------------

    def _validate_schema(self, item: Dict[str, Any]) -> List[str]:
        """Check the item against the base schema constraints."""
        errors = []
        iid = item.get("item_id", "<unknown>")

        required_fields = [
            "item_id", "tier", "category", "question_text", "question_type",
            "difficulty", "required_claims", "source_passage_ids",
            "applicable_versions", "valid_from", "valid_to",
            "annotator_id", "adjudicator_id", "adjudication_notes",
            "kappa_flag", "change_event_ids", "construction", "programmatic_generator",
        ]
        for field in required_fields:
            if field not in item:
                errors.append(f"[{iid}] Missing field: '{field}'")

        if item.get("tier") not in VALID_TIERS:
            errors.append(f"[{iid}] Invalid tier: {item.get('tier')!r}")
        if item.get("category") not in VALID_CATEGORIES:
            errors.append(f"[{iid}] Invalid category: {item.get('category')!r}")
        if item.get("question_type") not in VALID_QUESTION_TYPES:
            errors.append(f"[{iid}] Invalid question_type: {item.get('question_type')!r}")
        if item.get("difficulty") not in VALID_DIFFICULTIES:
            errors.append(f"[{iid}] Invalid difficulty: {item.get('difficulty')!r}")
        if item.get("construction") not in VALID_CONSTRUCTIONS:
            errors.append(f"[{iid}] Invalid construction: {item.get('construction')!r}")

        # Tier 2 must not be 'natural' construction
        if item.get("tier") == 2 and item.get("construction") == "natural":
            errors.append(f"[{iid}] Tier 2 item must not have construction='natural'")

        # Zero-tolerance: answerable items must have non-empty required_claims
        qt = item.get("question_type")
        rc = item.get("required_claims", [])
        if qt == "answerable" and (not isinstance(rc, list) or len(rc) == 0):
            errors.append(
                f"[{iid}] ZERO-TOLERANCE: answerable item has empty required_claims"
            )

        # programmatic_generator must match self.generator_name
        if item.get("programmatic_generator") != self.generator_name:
            errors.append(
                f"[{iid}] programmatic_generator mismatch: expected '{self.generator_name}', "
                f"got {item.get('programmatic_generator')!r}"
            )

        return errors

    def _full_validate(self, item: Dict[str, Any]) -> List[str]:
        """Run both schema validation and subclass-specific validation."""
        errors = self._validate_schema(item)
        errors.extend(self.validate_item(item))
        return errors

    # ------------------------------------------------------------------
    # Spot-check protocol (pre-registered §4.4)
    # ------------------------------------------------------------------

    def run_spot_check(
        self,
        batch: List[Dict[str, Any]],
        spot_check_fraction: float = 0.10,
        expanded: bool = False,
    ) -> Dict[str, Any]:
        """
        Run the pre-registered 10% spot-check (or 20% expanded check).

        Zero-tolerance rule: if >= 1 item in the sample fails validation,
        raise BatchRejectedError.

        Returns a report dict with:
          - sample_size, errors_found, error_details, decision
        """
        if expanded:
            spot_check_fraction = 0.20

        n_sample = max(1, round(len(batch) * spot_check_fraction))
        sample_indices = self._rng.sample(range(len(batch)), min(n_sample, len(batch)))
        sample = [batch[i] for i in sample_indices]

        all_errors = []
        for item in sample:
            errors = self._full_validate(item)
            all_errors.extend(errors)

        report = {
            "batch_size": len(batch),
            "spot_check_fraction": spot_check_fraction,
            "sample_size": len(sample),
            "errors_found": len(all_errors),
            "error_details": all_errors,
            "expanded": expanded,
            "decision": "PASS" if len(all_errors) == 0 else "REJECT",
        }

        if all_errors:
            raise BatchRejectedError(
                f"Spot-check FAILED ({len(all_errors)} error(s) in {len(sample)} sampled items). "
                f"Zero-tolerance rule triggered: entire batch rejected.\n"
                f"Errors:\n" + "\n".join(f"  - {e}" for e in all_errors) + "\n"
                f"Debug the generator, update unit tests, regenerate the batch, "
                f"then run an expanded 20% spot-check before freezing."
            )

        return report

    # ------------------------------------------------------------------
    # Batch persistence
    # ------------------------------------------------------------------

    def save_batch(
        self,
        batch: List[Dict[str, Any]],
        output_path: str,
        overwrite: bool = False,
    ) -> str:
        """
        Save the batch to a JSON file and return a SHA-256 hash of the contents.

        Raises FileExistsError if output_path exists and overwrite=False.
        """
        if os.path.isfile(output_path) and not overwrite:
            raise FileExistsError(
                f"Output file already exists: {output_path}. "
                "Pass overwrite=True to overwrite, or choose a new path."
            )
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        content = json.dumps(batch, indent=2, ensure_ascii=False)
        sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(content)
        return sha256

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    @staticmethod
    def _make_item_id(set_prefix: str, category: str, seq: int) -> str:
        """
        Generate a schema-compliant item_id.
        set_prefix: 'dev' or 'test'
        category: 'factual', 'procedural', 'diagnostic', 'multi_hop', 'unanswerable'
        seq: integer >= 1
        """
        abbrevs = {
            "factual": "fct",
            "procedural": "prc",
            "diagnostic": "dgn",
            "multi_hop": "mhp",
            "unanswerable": "una",
        }
        abbrev = abbrevs.get(category, category[:3])
        return f"{set_prefix}-{abbrev}-{seq:03d}"

    @staticmethod
    def _today_iso() -> str:
        """Return today's date as ISO 8601 string."""
        return date.today().isoformat()
