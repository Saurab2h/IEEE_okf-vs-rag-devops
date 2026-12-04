"""
Unit tests for programmatic benchmark item generators.

Tests verify:
 - GeneratorBase schema validation
 - Zero-tolerance spot-check rule
 - PerturbationGenerator produces valid items
 - Perturbation items have empty required_claims (gold by construction)
 - Perturbation modifies the question text
"""

import json
import sys
import tempfile
from pathlib import Path

import pytest

# Allow running from project root
_PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from data.benchmark.programmatic_generators.generator_base import (
    GeneratorBase,
    BatchRejectedError,
    SchemaValidationError,
    VALID_CATEGORIES,
)
from data.benchmark.programmatic_generators.perturbation_generator import PerturbationGenerator
from data.benchmark.programmatic_generators.config_cli_generator import ConfigCliGenerator


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_valid_source_item(item_id="dev-fct-001", category="factual", difficulty=2):
    return {
        "item_id": item_id,
        "tier": 1,
        "category": category,
        "question_text": "What command do you use to check logs of a CrashLoopBackOff pod in Kubernetes?",
        "question_type": "answerable",
        "difficulty": difficulty,
        "required_claims": ["Use 'kubectl logs <pod-name>' to retrieve container log output."],
        "source_passage_ids": ["k8s-incident-001-chunk-001"],
        "applicable_versions": ["1.26-1.31"],
        "valid_from": "2024-01-01",
        "valid_to": "",
        "annotator_id": "PENDING",
        "adjudicator_id": None,
        "adjudication_notes": "",
        "kappa_flag": False,
        "change_event_ids": [],
        "construction": "natural",
        "programmatic_generator": None,
    }


# ---------------------------------------------------------------------------
# GeneratorBase (via ConcreteGenerator stub)
# ---------------------------------------------------------------------------

class ConcreteGenerator(GeneratorBase):
    """Minimal concrete generator for testing the base class."""
    generator_name = "ConcreteGenerator"

    def generate_batch(self, n: int):
        return []

    def validate_item(self, item):
        return []


class BrokenGenerator(GeneratorBase):
    """Generator that always produces schema-invalid items."""
    generator_name = "ConcreteGenerator"  # Same name so schema check passes

    def generate_batch(self, n: int):
        return [{"item_id": "bad-001"}]  # Missing required fields

    def validate_item(self, item):
        return ["deliberate test error"]


def test_schema_validation_catches_missing_fields():
    gen = ConcreteGenerator()
    item = {"item_id": "test-fct-001", "programmatic_generator": "ConcreteGenerator"}
    errors = gen._validate_schema(item)
    assert len(errors) > 0
    assert any("Missing field" in e for e in errors)


def test_schema_validation_valid_item():
    gen = ConcreteGenerator()
    item = {
        "item_id": "test-prc-001",
        "tier": 2,
        "category": "procedural",
        "question_text": "How do you roll back a Kubernetes deployment?",
        "question_type": "answerable",
        "difficulty": 2,
        "required_claims": ["Use 'kubectl rollout undo deployment/<name>'."],
        "source_passage_ids": ["k8s-rollback-001-chunk-001"],
        "applicable_versions": ["1.26-1.31"],
        "valid_from": "2024-01-01",
        "valid_to": "",
        "annotator_id": "PROGRAMMATIC",
        "adjudicator_id": None,
        "adjudication_notes": "",
        "kappa_flag": False,
        "change_event_ids": [],
        "construction": "programmatic",
        "programmatic_generator": "ConcreteGenerator",
    }
    errors = gen._validate_schema(item)
    assert errors == [], f"Unexpected errors: {errors}"


def test_zero_tolerance_answerable_empty_claims():
    gen = ConcreteGenerator()
    item = {
        "item_id": "test-fct-001",
        "tier": 2,
        "category": "factual",
        "question_text": "What is a pod?",
        "question_type": "answerable",
        "difficulty": 1,
        "required_claims": [],  # VIOLATION
        "source_passage_ids": ["doc-001"],
        "applicable_versions": ["1.26-1.31"],
        "valid_from": "2024-01-01",
        "valid_to": "",
        "annotator_id": "PROGRAMMATIC",
        "adjudicator_id": None,
        "adjudication_notes": "",
        "kappa_flag": False,
        "change_event_ids": [],
        "construction": "programmatic",
        "programmatic_generator": "ConcreteGenerator",
    }
    errors = gen._validate_schema(item)
    assert any("ZERO-TOLERANCE" in e for e in errors)


def test_spot_check_raises_on_invalid_item():
    gen = BrokenGenerator()
    batch = gen.generate_batch(1)
    with pytest.raises(BatchRejectedError):
        gen.run_spot_check(batch, spot_check_fraction=1.0)


# ---------------------------------------------------------------------------
# PerturbationGenerator
# ---------------------------------------------------------------------------

@pytest.fixture
def perturb_gen():
    return PerturbationGenerator(seed=42)


@pytest.fixture
def source_items():
    return [_make_valid_source_item(f"dev-fct-{i:03d}") for i in range(1, 6)]


def test_perturbation_generates_correct_count(perturb_gen, source_items):
    batch = perturb_gen.generate_batch(source_items, n=3)
    assert len(batch) == 3


def test_perturbation_all_unanswerable(perturb_gen, source_items):
    batch = perturb_gen.generate_batch(source_items)
    for item in batch:
        assert item["question_type"] == "unanswerable"
        assert item["required_claims"] == [], f"Item {item['item_id']} should have empty claims"
        assert item["construction"] == "perturbation"
        assert item["category"] == "unanswerable"


def test_perturbation_modifies_question(perturb_gen, source_items):
    batch = perturb_gen.generate_batch(source_items)
    for item in batch:
        orig = item["_original_question"]
        new = item["question_text"]
        assert orig != new, f"Item {item['item_id']}: perturbation did not change question"


def test_perturbation_passes_spot_check(perturb_gen, source_items):
    batch = perturb_gen.generate_batch(source_items)
    report = perturb_gen.run_spot_check(batch, spot_check_fraction=1.0)
    assert report["decision"] == "PASS"
    assert report["errors_found"] == 0


def test_perturbation_save_and_load(perturb_gen, source_items):
    batch = perturb_gen.generate_batch(source_items, n=2)
    with tempfile.TemporaryDirectory() as tmpdir:
        out_path = str(Path(tmpdir) / "test_batch.json")
        sha = perturb_gen.save_batch(batch, out_path)
        assert sha and len(sha) == 64  # SHA-256 hex digest
        with open(out_path) as f:
            loaded = json.load(f)
        assert len(loaded) == 2


def test_make_item_id():
    assert GeneratorBase._make_item_id("dev", "unanswerable", 1) == "dev-una-001"
    assert GeneratorBase._make_item_id("test", "factual", 42) == "test-fct-042"
    assert GeneratorBase._make_item_id("dev", "multi_hop", 7) == "dev-mhp-007"


# ---------------------------------------------------------------------------
# ConfigCliGenerator
# ---------------------------------------------------------------------------

def test_config_cli_generator_batch():
    gen = ConfigCliGenerator()
    batch = gen.generate_batch(55)
    assert len(batch) == 55
    for item in batch:
        assert item["tier"] == 2
        assert item["construction"] == "programmatic"
        assert item["programmatic_generator"] == "ConfigCliGenerator"
        assert len(item["required_claims"]) > 0
        assert len(item["source_passage_ids"]) > 0


def test_config_cli_generator_spot_check():
    gen = ConfigCliGenerator()
    batch = gen.generate_batch(55)
    report = gen.run_spot_check(batch, spot_check_fraction=0.10)
    assert report["decision"] == "PASS"
    assert report["errors_found"] == 0
