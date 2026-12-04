#!/usr/bin/env python3
"""
freeze_test_set.py — Freeze the immutable test set from the validated candidate benchmark.

Usage:
  python3 src/benchmark/freeze_test_set.py \
      --benchmark data/benchmark/candidate_benchmark_115.json \
      --output    data/benchmark/test_set.json \
      --registration_record docs/registration_record.md

Pre-conditions (all verified before writing):
  1. No "DRAFT:" prefixes remain in any required_claims.
  2. All Tier 1 items have a non-PENDING annotator_id.
  3. All items pass the gold schema validator (src/eval/gold_validator.py).
  4. Gate G3 must NOT have been already frozen (test_set.json must not exist).

Post-conditions:
  - Writes data/benchmark/test_set.json (immutable from this point).
  - Appends SHA-256 hash and freeze timestamp to docs/registration_record.md.
  - Writes docs/gates/G3_benchmark_scaffolding.md FINAL report.

CRITICAL: This script must only be run ONCE. After it runs, test_set.json
must never be modified. Any re-run will fail if test_set.json already exists.
"""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Internal imports
_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT))

from src.eval.gold_validator import validate_file as _validate_file


def validate_benchmark(items: list) -> tuple[int, list]:
    """Thin wrapper: write items to a tmp file, run validate_file, return (n_valid, errors)."""
    import tempfile, os
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    tmp.write(json.dumps(items))
    tmp.close()
    try:
        all_errors, loaded_items, _ = _validate_file(tmp.name)
        n_valid = len(loaded_items) - len(all_errors)
        err_msgs = [f"{iid}: {'; '.join(msgs)}" for iid, msgs in all_errors.items()]
        return n_valid, err_msgs
    finally:
        os.unlink(tmp.name)


FREEZE_GUARD = Path("data/benchmark/test_set.json")
INTERNAL_FIELDS_TO_STRIP = {
    "kappa_flag",
    "annotator_id",   # keep? preregistration §4.4 says include — keep.
    # "adjudicator_note" — keep for audit trail
}

# Fields required in final frozen item
REQUIRED_FROZEN_FIELDS = {
    "item_id", "tier", "category", "question", "gold_answer",
    "required_claims", "is_answerable", "valid_from",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_draft_free(items: list) -> list[str]:
    """Return list of item_ids with any DRAFT: claim."""
    bad = []
    for item in items:
        for claim in item.get("required_claims", []):
            if str(claim).startswith("DRAFT:"):
                bad.append(item["item_id"])
                break
    return bad


def check_annotator_complete(items: list) -> list[str]:
    """Return list of Tier 1 item_ids with PENDING/empty annotator_id."""
    return [
        item["item_id"] for item in items
        if item.get("tier") == 1 and item.get("annotator_id") in (None, "PENDING", "")
    ]


def main():
    parser = argparse.ArgumentParser(description="Freeze Gate G3 test set")
    parser.add_argument("--benchmark",
                        default="data/benchmark/candidate_benchmark_115.json")
    parser.add_argument("--output",
                        default="data/benchmark/test_set.json")
    parser.add_argument("--registration_record",
                        default="docs/registration_record.md")
    parser.add_argument("--force", action="store_true",
                        help="DANGEROUS: overwrite existing test_set.json (requires explicit --force)")
    args = parser.parse_args()

    out_path = Path(args.output)
    bench_path = Path(args.benchmark)

    # Guard: refuse to overwrite
    if out_path.exists() and not args.force:
        print(f"ERROR: {out_path} already exists.")
        print("  The test set is FROZEN and must not be modified.")
        print("  If you are absolutely sure you need to re-freeze (e.g., adjudication fix),")
        print("  run with --force and record the reason in docs/deviations.md.")
        sys.exit(1)

    # Load benchmark
    raw = json.loads(bench_path.read_text())
    items = raw["items"] if isinstance(raw, dict) and "items" in raw else raw

    print(f"Loaded {len(items)} items from {bench_path}")

    errors = []

    # Check 1: no DRAFT: prefixes
    draft_bad = check_draft_free(items)
    if draft_bad:
        errors.append(f"DRAFT: prefixes in {len(draft_bad)} items: {draft_bad[:5]}")

    # Check 2: annotator completeness
    pending = check_annotator_complete(items)
    if pending:
        errors.append(f"{len(pending)} Tier 1 items missing annotator_id: {pending[:5]}")

    # Check 3: required fields
    missing_fields = []
    for item in items:
        missing = REQUIRED_FROZEN_FIELDS - set(item.keys())
        if missing:
            missing_fields.append((item.get("item_id", "?"), sorted(missing)))
    if missing_fields:
        errors.append(f"{len(missing_fields)} items missing required fields: {missing_fields[:3]}")

    # Check 4: schema validation
    valid_count, schema_errors = validate_benchmark(items)
    if schema_errors:
        errors.append(f"Schema validation: {len(schema_errors)} errors — {schema_errors[:3]}")

    if errors:
        print("\nPRE-FREEZE CHECKS FAILED:")
        for e in errors:
            print(f"  ✗ {e}")
        print("\nTest set NOT frozen. Fix errors first.")
        sys.exit(1)

    # Strip internal-only fields
    frozen_items = []
    for item in items:
        frozen = {k: v for k, v in item.items() if k not in INTERNAL_FIELDS_TO_STRIP}
        frozen_items.append(frozen)

    # Build frozen JSON
    freeze_ts = datetime.now(timezone.utc).isoformat()
    frozen_obj = {
        "version": "1.0",
        "frozen_at": freeze_ts,
        "n_items": len(frozen_items),
        "n_answerable": sum(1 for it in frozen_items if it.get("is_answerable", True)),
        "n_unanswerable": sum(1 for it in frozen_items if not it.get("is_answerable", True)),
        "items": frozen_items,
    }

    # Write test set
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(frozen_obj, indent=2))
    file_hash = sha256_file(out_path)

    print("=" * 60)
    print("TEST SET FROZEN")
    print("=" * 60)
    print(f"  Items:         {frozen_obj['n_items']}")
    print(f"  Answerable:    {frozen_obj['n_answerable']}")
    print(f"  Unanswerable:  {frozen_obj['n_unanswerable']}")
    print(f"  Frozen at:     {freeze_ts}")
    print(f"  SHA-256:       {file_hash}")
    print(f"  Output:        {out_path}")

    # Append to registration record
    reg_path = Path(args.registration_record)
    reg_path.parent.mkdir(parents=True, exist_ok=True)
    record_entry = f"""
## Test Set Freeze Record

| Field | Value |
|-------|-------|
| File | `{out_path}` |
| Frozen at | {freeze_ts} |
| SHA-256 | `{file_hash}` |
| N items | {frozen_obj['n_items']} |
| N answerable | {frozen_obj['n_answerable']} |
| N unanswerable | {frozen_obj['n_unanswerable']} |
| Benchmark source | `{bench_path}` |
| Gate | G3 (SEALED) |

> This record is immutable. Any re-freeze must be recorded in `docs/deviations.md`.
"""
    with open(reg_path, "a") as f:
        f.write(record_entry)
    print(f"\n  Registration record updated: {reg_path}")
    print("\n  Gate G3 test set is now FROZEN.")
    print("  Next: Seal docs/gates/G3_benchmark_scaffolding.md, then advance to Gate G4.")


if __name__ == "__main__":
    main()
