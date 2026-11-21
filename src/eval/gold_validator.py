#!/usr/bin/env python3
"""
gold_validator.py — Validates a JSON file of benchmark items against the G3 schema.

Usage:
    python src/eval/gold_validator.py <path_to_items.json>

Exit codes:
    0 — all items valid
    1 — one or more invalid items found
    2 — file not found or JSON parse error
"""

import json
import sys
import os
from collections import defaultdict

# ---------------------------------------------------------------------------
# Schema constants (derived from data/benchmark/schema.json)
# ---------------------------------------------------------------------------

REQUIRED_FIELDS = [
    "item_id",
    "tier",
    "category",
    "question_text",
    "question_type",
    "difficulty",
    "required_claims",
    "source_passage_ids",
    "applicable_versions",
    "valid_from",
    "valid_to",
    "annotator_id",
    "adjudicator_id",
    "adjudication_notes",
    "kappa_flag",
    "change_event_ids",
    "construction",
    "programmatic_generator",
]

VALID_TIERS = {1, 2}
VALID_CATEGORIES = {"factual", "procedural", "diagnostic", "multi_hop", "unanswerable"}
VALID_QUESTION_TYPES = {"answerable", "unanswerable"}
VALID_DIFFICULTIES = {1, 2, 3}
VALID_CONSTRUCTIONS = {"natural", "programmatic", "perturbation"}


def validate_item(item, idx):
    """Validate a single benchmark item. Returns a list of error strings."""
    errors = []
    item_id = item.get("item_id", f"<item #{idx}>")

    # 1. Required fields present
    for field in REQUIRED_FIELDS:
        if field not in item:
            errors.append(f"[{item_id}] Missing required field: '{field}'")

    # Abort early if too many fields are missing to avoid cascade errors
    if len(errors) > 5:
        return errors

    # 2. Field type and value checks
    tier = item.get("tier")
    if tier not in VALID_TIERS:
        errors.append(f"[{item_id}] 'tier' must be 1 or 2, got: {tier!r}")

    category = item.get("category")
    if category not in VALID_CATEGORIES:
        errors.append(
            f"[{item_id}] 'category' must be one of {sorted(VALID_CATEGORIES)}, got: {category!r}"
        )

    question_type = item.get("question_type")
    if question_type not in VALID_QUESTION_TYPES:
        errors.append(
            f"[{item_id}] 'question_type' must be 'answerable' or 'unanswerable', got: {question_type!r}"
        )

    difficulty = item.get("difficulty")
    if difficulty not in VALID_DIFFICULTIES:
        errors.append(
            f"[{item_id}] 'difficulty' must be 1, 2, or 3, got: {difficulty!r}"
        )

    question_text = item.get("question_text", "")
    if not isinstance(question_text, str) or len(question_text.strip()) < 10:
        errors.append(
            f"[{item_id}] 'question_text' must be a non-empty string (min 10 chars)"
        )

    required_claims = item.get("required_claims")
    if not isinstance(required_claims, list):
        errors.append(f"[{item_id}] 'required_claims' must be a list")
        required_claims = []

    # 3. ZERO TOLERANCE: answerable items must have non-empty required_claims
    if question_type == "answerable" and len(required_claims) == 0:
        errors.append(
            f"[{item_id}] ZERO-TOLERANCE VIOLATION: answerable item has empty 'required_claims'"
        )

    # 4. List fields must be lists
    for list_field in ("source_passage_ids", "applicable_versions", "change_event_ids"):
        val = item.get(list_field)
        if val is not None and not isinstance(val, list):
            errors.append(f"[{item_id}] '{list_field}' must be a list, got: {type(val).__name__}")

    # 5. Boolean field
    kappa_flag = item.get("kappa_flag")
    if not isinstance(kappa_flag, bool):
        errors.append(f"[{item_id}] 'kappa_flag' must be a boolean, got: {type(kappa_flag).__name__}")

    # 6. Construction value
    construction = item.get("construction")
    if construction not in VALID_CONSTRUCTIONS:
        errors.append(
            f"[{item_id}] 'construction' must be one of {sorted(VALID_CONSTRUCTIONS)}, got: {construction!r}"
        )

    # 7. Tier/construction consistency
    if tier == 2 and construction == "natural":
        errors.append(
            f"[{item_id}] Tier 2 items must not have construction='natural'"
        )

    # 8. programmatic_generator must be non-null for tier=2
    prog_gen = item.get("programmatic_generator")
    if tier == 2 and (prog_gen is None or prog_gen == ""):
        errors.append(
            f"[{item_id}] Tier 2 items must have a non-null 'programmatic_generator'"
        )
    if tier == 1 and construction == "natural" and prog_gen is not None:
        errors.append(
            f"[{item_id}] Tier 1 natural items must have 'programmatic_generator'=null"
        )

    # 9. Date ordering: valid_to >= valid_from (when both non-null)
    valid_from = item.get("valid_from")
    valid_to = item.get("valid_to")
    if valid_from is not None and valid_to is not None:
        if valid_to < valid_from:
            errors.append(
                f"[{item_id}] 'valid_to' ({valid_to}) must be >= 'valid_from' ({valid_from})"
            )

    # 10. unanswerable items must have construction=perturbation OR category=unanswerable
    if question_type == "unanswerable" and category != "unanswerable" and construction != "perturbation":
        errors.append(
            f"[{item_id}] unanswerable question_type should have category='unanswerable' or construction='perturbation'"
        )

    return errors


def compute_claim_stats(items):
    """Return stats dict on required_claims lengths."""
    counts = [len(item.get("required_claims", [])) for item in items]
    if not counts:
        return {}
    total = sum(counts)
    n = len(counts)
    return {
        "total_claims": total,
        "mean_claims_per_item": round(total / n, 2),
        "min_claims": min(counts),
        "max_claims": max(counts),
        "items_with_zero_claims": sum(1 for c in counts if c == 0),
    }


def validate_file(path):
    """Main validation routine. Returns (all_errors, items, stats)."""
    if not os.path.isfile(path):
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(2)

    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except json.JSONDecodeError as exc:
        print(f"ERROR: JSON parse error in {path}: {exc}", file=sys.stderr)
        sys.exit(2)

    if not isinstance(data, list):
        print("ERROR: Top-level JSON must be a list of benchmark items.", file=sys.stderr)
        sys.exit(2)

    all_errors = []
    seen_ids = {}
    invalid_indices = set()

    for idx, item in enumerate(data):
        if not isinstance(item, dict):
            all_errors.append(f"[item #{idx}] Item must be a JSON object, got {type(item).__name__}")
            invalid_indices.add(idx)
            continue

        # Duplicate item_id check
        item_id = item.get("item_id")
        if item_id in seen_ids:
            all_errors.append(
                f"[{item_id}] Duplicate item_id — also at index {seen_ids[item_id]}"
            )
        else:
            seen_ids[item_id] = idx

        item_errors = validate_item(item, idx)
        if item_errors:
            invalid_indices.add(idx)
            all_errors.extend(item_errors)

    return all_errors, data, invalid_indices


def print_report(path, all_errors, items, invalid_indices):
    total = len(items)
    invalid_count = len(invalid_indices)
    valid_count = total - invalid_count

    print("=" * 70)
    print(f"Gold Validator — {path}")
    print("=" * 70)
    print(f"Total items  : {total}")
    print(f"Valid items  : {valid_count}")
    print(f"Invalid items: {invalid_count}")
    print()

    # Category breakdown
    cat_counts = defaultdict(int)
    qt_counts = defaultdict(int)
    tier_counts = defaultdict(int)
    for item in items:
        cat_counts[item.get("category", "UNKNOWN")] += 1
        qt_counts[item.get("question_type", "UNKNOWN")] += 1
        tier_counts[item.get("tier", "UNKNOWN")] += 1

    print("Category distribution:")
    for cat, cnt in sorted(cat_counts.items()):
        pct = 100 * cnt / total if total else 0
        print(f"  {cat:<15} {cnt:>3}  ({pct:.1f}%)")
    print()

    print("Question type:")
    for qt, cnt in sorted(qt_counts.items()):
        print(f"  {qt:<15} {cnt:>3}")
    print()

    print("Tier distribution:")
    for tier, cnt in sorted(tier_counts.items()):
        print(f"  Tier {tier:<10} {cnt:>3}")
    print()

    # Claim stats (answerable items only)
    answerable_items = [item for item in items if item.get("question_type") == "answerable"]
    stats = compute_claim_stats(answerable_items)
    print("Required claims (answerable items only):")
    if stats:
        print(f"  Total claims          : {stats['total_claims']}")
        print(f"  Mean claims per item  : {stats['mean_claims_per_item']}")
        print(f"  Min claims            : {stats['min_claims']}")
        print(f"  Max claims            : {stats['max_claims']}")
        print(f"  Items with 0 claims   : {stats['items_with_zero_claims']}")
    else:
        print("  (no answerable items)")
    print()

    if all_errors:
        print(f"ERRORS ({len(all_errors)} total):")
        for err in all_errors:
            print(f"  {err}")
        print()
        # Highlight zero-tolerance violations
        zt = [e for e in all_errors if "ZERO-TOLERANCE" in e]
        if zt:
            print(f"[!] ZERO-TOLERANCE VIOLATIONS: {len(zt)}")
    else:
        print("All items passed validation.")

    print("=" * 70)
    return 1 if all_errors else 0


def main():
    if len(sys.argv) != 2:
        print("Usage: python src/eval/gold_validator.py <path_to_items.json>")
        sys.exit(1)

    path = sys.argv[1]
    all_errors, items, invalid_indices = validate_file(path)
    exit_code = print_report(path, all_errors, items, invalid_indices)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
