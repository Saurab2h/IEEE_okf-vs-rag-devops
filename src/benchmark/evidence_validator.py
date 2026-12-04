#!/usr/bin/env python3
"""
evidence_validator.py — Deterministic lexical & entity grounding audit for benchmark claims.

Verifies candidate claims against cited source chunks in data/corpus_snapshot/chunks/:
1. Source passage existence: All cited chunk IDs must exist.
2. Unanswerable check: Unanswerable items must have empty source passage IDs.
3. Entity & expression extraction:
   - CLI commands, subcommands, flags (e.g. `kubectl set image`, `--previous`)
   - Technical identifiers & API fields (e.g. `terminationGracePeriodSeconds`, `ClusterIP`)
   - Numerical values, units, versions, percentages (e.g. `30 seconds`, `25%`, `600 seconds`)
4. Grounding verification: Every extracted expression must exist in the concatenated text of cited passages.
5. Fail closed: Any missing expression marks the claim as FAILED.

Note: This provides a strict lexical audit and does not replace human semantic evaluation.
"""

import json
import re
import sys
from pathlib import Path
from typing import List, Dict, Any, Tuple, Set

REPO_ROOT = Path(__file__).resolve().parents[2]
CHUNK_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"

# Regex patterns for strict technical entity extraction
RE_BACKTICKS = re.compile(r"`([^`]+)`")
RE_COMMANDS = re.compile(r"\b(kubectl|docker)\s+[a-z0-9_-]+(?:\s+[a-z0-9_-]+)?", re.IGNORECASE)
RE_FLAGS = re.compile(r"--[a-z0-9_-]+(?:=[^\s]+)?", re.IGNORECASE)
RE_NUM_UNITS = re.compile(r"\b(\d+(?:\.\d+)?)\s*(seconds?|minutes?|hours?|days?|%|pp|bytes?|MB|Mi|Gi|Ki)\b", re.IGNORECASE)
RE_NUMBERS = re.compile(r"\b\d+(?:\.\d+)?\b")
RE_API_FIELDS = re.compile(r"\b(?:spec|metadata|status)\.[a-zA-Z0-9_\.]+\b")
RE_CAMEL_CASE = re.compile(r"\b[a-z]+[A-Z][a-zA-Z0-9]*\b")
RE_ALL_CAPS = re.compile(r"\b[A-Z]{3,}(?:_[A-Z0-9]+)*\b")


class EvidenceValidator:
    def __init__(self, chunk_dir: Path = CHUNK_DIR):
        self.chunk_dir = chunk_dir
        self.chunks_cache: Dict[str, Dict[str, Any]] = {}
        self._load_chunks()

    def _load_chunks(self):
        if not self.chunk_dir.exists():
            return
        for cf in sorted(self.chunk_dir.glob("*.json")):
            for ch in json.loads(cf.read_text(encoding="utf-8")):
                self.chunks_cache[ch["chunk_id"]] = ch

    def extract_verifiable_expressions(self, text: str) -> List[str]:
        """Extract technical terms, numbers, flags, commands, and fields that must be grounded."""
        expressions = set()

        # Clean DRAFT prefix
        cleaned = re.sub(r"^DRAFT\s*\[[^\]]+\]:\s*", "", text, flags=re.IGNORECASE).strip()

        # 1. Backticked terms
        for m in RE_BACKTICKS.finditer(cleaned):
            term = m.group(1).strip()
            if len(term) >= 2:
                expressions.add(term)

        # 2. Commands & subcommands
        for m in RE_COMMANDS.finditer(cleaned):
            expressions.add(m.group(0).strip())

        # 3. Flags
        for m in RE_FLAGS.finditer(cleaned):
            expressions.add(m.group(0).strip())

        # 4. Number + units
        for m in RE_NUM_UNITS.finditer(cleaned):
            expressions.add(m.group(0).strip())

        # 5. API fields
        for m in RE_API_FIELDS.finditer(cleaned):
            expressions.add(m.group(0).strip())

        # 6. CamelCase identifiers
        for m in RE_CAMEL_CASE.finditer(cleaned):
            term = m.group(0).strip()
            if term.lower() not in {"kubernetes", "dockerfile", "buildkit"}:
                expressions.add(term)

        # 7. ALL_CAPS terms (instructions, signals, exit reasons)
        for m in RE_ALL_CAPS.finditer(cleaned):
            term = m.group(0).strip()
            if term not in {"DRAFT", "UNVALIDATED", "UNVERIFIED", "THE", "AND", "FOR"}:
                expressions.add(term)

        # 8. Standalone specific numbers/versions
        for m in RE_NUMBERS.finditer(cleaned):
            num = m.group(0).strip()
            # Only add standalone significant numbers (e.g. exit codes, versions, defaults)
            if num in {"30", "600", "1", "137", "0.9", "1.6", "1.16", "1.26", "1.31", "24", "27"}:
                expressions.add(num)

        # Filter out trivial stop-like tokens
        filtered = []
        for e in sorted(expressions, key=len, reverse=True):
            if len(e) >= 2 and not e.isdigit():
                filtered.append(e)
            elif e.isdigit() and len(e) >= 1:
                filtered.append(e)
        return filtered

    def validate_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """Validate a single benchmark item."""
        item_id = item.get("item_id", "unknown")
        category = item.get("category", "unknown")
        q_type = item.get("question_type") or ("unanswerable" if category == "unanswerable" else "answerable")
        passage_ids = item.get("source_passage_ids") or item.get("evidence_passage_ids") or []
        raw_claims = item.get("required_claims") or item.get("candidate_claims") or []
        claims = [c["claim_text"] if isinstance(c, dict) and "claim_text" in c else c for c in raw_claims]

        # Check passage IDs exist
        missing_passages = [pid for pid in passage_ids if pid not in self.chunks_cache]

        if q_type == "unanswerable":
            # Unanswerable items must have NO passage IDs and NO required claims
            status = "PASS" if len(passage_ids) == 0 and len(claims) == 0 else "FAIL"
            return {
                "item_id": item_id,
                "category": category,
                "question_type": q_type,
                "status": status,
                "passage_ids": passage_ids,
                "missing_passages": missing_passages,
                "total_claims": 0,
                "claims_passed": 0,
                "claims_failed": 0,
                "claim_results": [],
            }

        if missing_passages or not passage_ids:
            return {
                "item_id": item_id,
                "category": category,
                "question_type": q_type,
                "status": "FAIL",
                "passage_ids": passage_ids,
                "missing_passages": missing_passages,
                "total_claims": len(claims),
                "claims_passed": 0,
                "claims_failed": len(claims),
                "claim_results": [{"claim": c, "passed": False, "missing_expressions": ["PASSAGE_IDS_MISSING"]} for c in claims],
            }

        # Build evidence text
        evidence_text = "\n\n".join(self.chunks_cache[pid]["text"] for pid in passage_ids)
        evidence_lower = evidence_text.lower()

        claim_results = []
        claims_passed = 0
        claims_failed = 0

        for claim in claims:
            exprs = self.extract_verifiable_expressions(claim)
            missing = []
            for expr in exprs:
                # Direct check or case-insensitive check
                if expr not in evidence_text and expr.lower() not in evidence_lower:
                    # Check if command has options or slightly different formatting
                    # (e.g. `kubectl set image deployment/<name>` vs general text)
                    missing.append(expr)

            passed = (len(missing) == 0)
            if passed:
                claims_passed += 1
            else:
                claims_failed += 1

            claim_results.append({
                "claim": claim,
                "passed": passed,
                "extracted_expressions": exprs,
                "missing_expressions": missing,
                "cited_passages": passage_ids,
            })

        item_status = "PASS" if claims_failed == 0 and claims_passed > 0 else "FAIL"
        return {
            "item_id": item_id,
            "category": category,
            "question_type": q_type,
            "status": item_status,
            "passage_ids": passage_ids,
            "missing_passages": [],
            "total_claims": len(claims),
            "claims_passed": claims_passed,
            "claims_failed": claims_failed,
            "claim_results": claim_results,
        }

    def audit_dataset(self, items: Any) -> Dict[str, Any]:
        """Audit an entire list or dataset of benchmark items."""
        if isinstance(items, dict) and "items" in items:
            items_list = items["items"]
        elif isinstance(items, list):
            items_list = items
        else:
            raise ValueError("Input dataset must be a list of items or dict with 'items' key")

        total_items = len(items_list)
        items_passed = 0
        items_failed = 0
        total_claims = 0
        claims_passed = 0
        claims_failed = 0
        failures_by_category: Dict[str, int] = {}
        item_reports = []

        for item in items_list:
            report = self.validate_item(item)
            item_reports.append(report)
            cat = report["category"]
            if report["status"] == "PASS":
                items_passed += 1
            else:
                items_failed += 1
                failures_by_category[cat] = failures_by_category.get(cat, 0) + 1

            total_claims += report["total_claims"]
            claims_passed += report["claims_passed"]
            claims_failed += report["claims_failed"]

        return {
            "total_items": total_items,
            "items_passed": items_passed,
            "items_failed": items_failed,
            "total_claims": total_claims,
            "claims_passed": claims_passed,
            "claims_failed": claims_failed,
            "failures_by_category": failures_by_category,
            "item_reports": item_reports,
        }


def main():
    if len(sys.argv) > 1:
        target_path = Path(sys.argv[1])
    else:
        target_path = REPO_ROOT / "data" / "benchmark" / "pilot_set.json"

    if not target_path.exists():
        print(f"ERROR: Target file not found: {target_path}", file=sys.stderr)
        sys.exit(1)

    items = json.loads(target_path.read_text(encoding="utf-8"))
    validator = EvidenceValidator()
    summary = validator.audit_dataset(items)

    print("=" * 75)
    print("DETERMINISTIC LEXICAL & ENTITY EVIDENCE AUDIT REPORT")
    print(f"Target: {target_path}")
    print("=" * 75)
    print(f"Total Items Audited:        {summary['total_items']}")
    print(f"Items Passing:              {summary['items_passed']}")
    print(f"Items Failing:              {summary['items_failed']}")
    print(f"Total Claims Audited:       {summary['total_claims']}")
    print(f"Claims Passing Grounding:   {summary['claims_passed']} ({summary['claims_passed']/max(1, summary['total_claims'])*100:.1f}%)")
    print(f"Claims Failing Grounding:   {summary['claims_failed']} ({summary['claims_failed']/max(1, summary['total_claims'])*100:.1f}%)")
    print("\n--- Failure Count by Category ---")
    for cat, count in sorted(summary["failures_by_category"].items()):
        print(f"  {cat}: {count} failing items")

    print("\n--- Detailed Audit for Failing Claims ---")
    for rep in summary["item_reports"]:
        if rep["status"] == "FAIL":
            print(f"\n[{rep['item_id']}] Category: {rep['category']} (Cited: {rep['passage_ids']})")
            for cr in rep["claim_results"]:
                if not cr["passed"]:
                    print(f"  ✗ CLAIM: {cr['claim'][:100]}...")
                    print(f"    Missing Expressions: {cr['missing_expressions']}")
                    print(f"    Cited Passages:      {cr['cited_passages']}")

    sys.exit(0 if summary["items_failed"] == 0 else 1)


if __name__ == "__main__":
    main()
