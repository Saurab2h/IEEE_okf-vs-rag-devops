#!/usr/bin/env python3
"""
process_adjudication.py — Merge adjudicated verdicts into candidate_benchmark_115.json.

Usage:
  python3 src/analysis/process_adjudication.py \
      --adjudication data/benchmark/adjudication.json \
      --benchmark    data/benchmark/candidate_benchmark_115.json \
      --rater1       data/benchmark/rater1_verdicts.json \
      --annotator_id "Saurabh Pandey" \
      --output       data/benchmark/candidate_benchmark_115.json

Adjudication file format:
  A JSON list of objects:
  [
    {
      "item_id": "t1-001",
      "final_verdict": "ANSWERABLE",         # or "UNANSWERABLE"
      "final_answer": "The final gold answer text",
      "final_required_claims": ["claim 1", "claim 2"],
      "adjudicator_note": "Free-text rationale"
    },
    ...
  ]

This script:
  1. Strips all "DRAFT:" prefixes from required_claims in Tier 1 items.
  2. Applies adjudicated answers and verdicts for discordant items.
  3. Sets annotator_id from --annotator_id on all Tier 1 items.
  4. Verifies no DRAFT: prefixes remain.
  5. Reports any items still missing annotator_id.
"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime, timezone


def load_json(path: str):
    return json.loads(Path(path).read_text())


def save_json(path: str, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Merge adjudication into candidate benchmark")
    parser.add_argument("--adjudication", required=True)
    parser.add_argument("--benchmark", required=True)
    parser.add_argument("--rater1", required=False, help="Rater1 verdicts (for annotator_id assignment)")
    parser.add_argument("--annotator_id", required=True, help="Primary annotator name/ID")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    # Load inputs
    adj_list = load_json(args.adjudication)
    benchmark_raw = load_json(args.benchmark)
    items = benchmark_raw["items"] if isinstance(benchmark_raw, dict) and "items" in benchmark_raw else benchmark_raw

    adj_map = {a["item_id"]: a for a in adj_list}

    # Process each item
    n_draft_stripped = 0
    n_adjudicated = 0
    n_annotator_set = 0
    errors = []

    for item in items:
        iid = item.get("item_id", "UNKNOWN")
        tier = item.get("tier", 0)

        # 1. Strip DRAFT: prefixes from required_claims (Tier 1 items)
        if tier == 1 and "required_claims" in item:
            new_claims = []
            for claim in item["required_claims"]:
                if claim.startswith("DRAFT:"):
                    new_claims.append(claim[len("DRAFT:"):].strip())
                    n_draft_stripped += 1
                else:
                    new_claims.append(claim)
            item["required_claims"] = new_claims

        # 2. Apply adjudicated verdicts
        if iid in adj_map:
            adj = adj_map[iid]
            if "final_verdict" in adj:
                item["is_answerable"] = (adj["final_verdict"].upper() == "ANSWERABLE")
            if "final_answer" in adj:
                item["gold_answer"] = adj["final_answer"]
            if "final_required_claims" in adj:
                item["required_claims"] = adj["final_required_claims"]
            if "adjudicator_note" in adj:
                item["adjudicator_note"] = adj["adjudicator_note"]
            n_adjudicated += 1

        # 3. Set annotator_id for Tier 1 items
        if tier == 1 and item.get("annotator_id") in (None, "PENDING", ""):
            item["annotator_id"] = args.annotator_id
            n_annotator_set += 1

    # 4. Verify no DRAFT: prefixes remain
    draft_remaining = []
    for item in items:
        for claim in item.get("required_claims", []):
            if claim.startswith("DRAFT:"):
                draft_remaining.append(item["item_id"])
                break

    if draft_remaining:
        errors.append(f"DRAFT: prefixes still present in {len(draft_remaining)} items: {draft_remaining[:5]}")

    # 5. Check annotator_id completeness for Tier 1
    pending_annotators = [
        item["item_id"] for item in items
        if item.get("tier") == 1 and item.get("annotator_id") in (None, "PENDING", "")
    ]
    if pending_annotators:
        errors.append(f"{len(pending_annotators)} Tier 1 items still have no annotator_id: {pending_annotators[:5]}")

    # Report
    print("=" * 60)
    print("ADJUDICATION MERGE REPORT")
    print("=" * 60)
    print(f"  Total items:            {len(items)}")
    print(f"  DRAFT: prefixes stripped: {n_draft_stripped}")
    print(f"  Items adjudicated:      {n_adjudicated}")
    print(f"  Annotator IDs set:      {n_annotator_set}")
    print(f"  DRAFT: prefixes remaining: {len(draft_remaining)}")
    print(f"  Pending annotator IDs:  {len(pending_annotators)}")

    if errors:
        print("\nERRORS:")
        for e in errors:
            print(f"  ✗ {e}")
        print("\nMerge FAILED — fix errors before freezing test set.")
        sys.exit(1)

    # Save
    if isinstance(benchmark_raw, dict) and "items" in benchmark_raw:
        benchmark_raw["items"] = items
        benchmark_raw["last_updated"] = datetime.now(timezone.utc).isoformat()
        save_json(args.output, benchmark_raw)
    else:
        save_json(args.output, items)

    print(f"\n✓ Merged benchmark saved to: {args.output}")
    print("  Ready to run: python3 src/benchmark/freeze_test_set.py")


if __name__ == "__main__":
    main()
