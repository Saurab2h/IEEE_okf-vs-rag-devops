#!/usr/bin/env python3
"""
corpus_stats.py — Print statistics about the fetched corpus and its chunks.

Usage:
    python src/corpus/corpus_stats.py [--manifest PATH] [--chunk-dir PATH]

Reads MANIFEST_fetched.json and all chunk JSON files in data/corpus_snapshot/chunks/.
Prints a statistics table: total docs, total chunks, total characters,
characters per doc (mean/min/max), chunk distribution by category.

Dependencies: stdlib + json + numpy only (as per requirements.lock).
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Any

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False
    print("WARNING: numpy not found; mean/min/max computed with stdlib.", file=sys.stderr)

# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST_fetched.json"
DEFAULT_CHUNK_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"


# ---------------------------------------------------------------------------
# Stats helpers
# ---------------------------------------------------------------------------

def _mean(vals: List[float]) -> float:
    if not vals:
        return 0.0
    if HAS_NUMPY:
        return float(np.mean(vals))
    return sum(vals) / len(vals)


def _min(vals: List[float]) -> float:
    return float(min(vals)) if vals else 0.0


def _max(vals: List[float]) -> float:
    return float(max(vals)) if vals else 0.0


def _std(vals: List[float]) -> float:
    if not vals:
        return 0.0
    if HAS_NUMPY:
        return float(np.std(vals))
    m = _mean(vals)
    return (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5


def print_table(title: str, rows: List[List[Any]], headers: List[str]) -> None:
    col_widths = [max(len(str(h)), max((len(str(r[i])) for r in rows), default=0))
                  for i, h in enumerate(headers)]
    sep = "+-" + "-+-".join("-" * w for w in col_widths) + "-+"
    header_row = "| " + " | ".join(str(h).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
    print(f"\n{'=' * len(sep)}")
    print(f" {title}")
    print(sep)
    print(header_row)
    print(sep)
    for row in rows:
        print("| " + " | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(headers))) + " |")
    print(sep)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Print corpus statistics")
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST),
                        help="Path to MANIFEST_fetched.json")
    parser.add_argument("--chunk-dir", default=str(DEFAULT_CHUNK_DIR),
                        help="Directory containing chunk JSON files")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    chunk_dir = Path(args.chunk_dir)

    # ---- Load manifest -------------------------------------------------------
    if not manifest_path.exists():
        print(f"ERROR: Manifest not found: {manifest_path}", file=sys.stderr)
        print("Run fetch_corpus.py first.", file=sys.stderr)
        sys.exit(1)

    with open(manifest_path, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)

    documents = manifest.get("documents", [])
    fetch_summary = manifest.get("fetch_summary", {})

    # ---- Categorise docs -----------------------------------------------------
    ok_docs = [d for d in documents if d.get("status") == "ok"]
    failed_docs = [d for d in documents if d.get("status") != "ok"]

    # ---- Load chunks ---------------------------------------------------------
    category_chunks: Dict[str, int] = {}
    category_chars: Dict[str, int] = {}
    doc_chunk_counts: Dict[str, int] = {}
    doc_char_counts: Dict[str, int] = {}

    all_chunk_counts = []
    all_char_counts = []
    total_chunks = 0

    for doc in ok_docs:
        doc_id = doc["id"]
        category = doc.get("category", "unknown")
        chunk_file = chunk_dir / (doc_id + ".json")

        if not chunk_file.exists():
            doc_chunk_counts[doc_id] = 0
            doc_char_counts[doc_id] = 0
            continue

        with open(chunk_file, "r", encoding="utf-8") as fh:
            chunks = json.load(fh)

        n_chunks = len(chunks)
        n_chars = sum(len(c.get("text", "")) for c in chunks)

        doc_chunk_counts[doc_id] = n_chunks
        doc_char_counts[doc_id] = n_chars

        category_chunks[category] = category_chunks.get(category, 0) + n_chunks
        category_chars[category] = category_chars.get(category, 0) + n_chars

        all_chunk_counts.append(n_chunks)
        all_char_counts.append(n_chars)
        total_chunks += n_chunks

    total_chars = sum(all_char_counts)

    # ---- Summary table -------------------------------------------------------
    print("\n" + "=" * 60)
    print(" CORPUS STATISTICS REPORT")
    print("=" * 60)
    print(f" Manifest:    {manifest_path}")
    print(f" Chunk dir:   {chunk_dir}")
    print(f" Snapshot:    {manifest.get('snapshot_start', 'PLACEHOLDER_FETCH_DATE')[:19]}")
    print(f" Domain:      {manifest.get('domain', 'Kubernetes + Docker')}")
    print("=" * 60)

    print_table("OVERVIEW", [
        ["Total documents planned", len(documents)],
        ["Documents fetched OK", len(ok_docs)],
        ["Documents failed", len(failed_docs)],
        ["Total chunks", total_chunks],
        ["Total characters (chunks)", total_chars],
        ["Chunks with data loaded", sum(1 for v in all_chunk_counts if v > 0)],
    ], ["Metric", "Value"])

    if all_char_counts:
        print_table("CHARACTERS PER DOCUMENT", [
            ["Mean", f"{_mean(all_char_counts):.1f}"],
            ["Std", f"{_std(all_char_counts):.1f}"],
            ["Min", f"{_min(all_char_counts):.0f}"],
            ["Max", f"{_max(all_char_counts):.0f}"],
            ["Median", f"{float(sorted(all_char_counts)[len(all_char_counts) // 2]):.0f}"],
        ], ["Stat", "Value"])

        print_table("CHUNKS PER DOCUMENT", [
            ["Mean", f"{_mean(all_chunk_counts):.1f}"],
            ["Std", f"{_std(all_chunk_counts):.1f}"],
            ["Min", f"{_min(all_chunk_counts):.0f}"],
            ["Max", f"{_max(all_chunk_counts):.0f}"],
        ], ["Stat", "Value"])

    # ---- Category breakdown --------------------------------------------------
    if category_chunks:
        cat_rows = []
        for cat in sorted(category_chunks.keys()):
            n_docs = sum(1 for d in ok_docs if d.get("category") == cat)
            cat_rows.append([
                cat,
                n_docs,
                category_chunks[cat],
                category_chars.get(cat, 0),
                f"{category_chunks[cat] / total_chunks * 100:.1f}%" if total_chunks else "0%",
            ])
        print_table(
            "CHUNK DISTRIBUTION BY CATEGORY",
            cat_rows,
            ["Category", "Docs", "Chunks", "Chars", "% of Total"],
        )

    # ---- Per-document detail -------------------------------------------------
    if doc_chunk_counts:
        doc_rows = []
        for doc in ok_docs:
            doc_id = doc["id"]
            doc_rows.append([
                doc_id,
                doc.get("category", ""),
                doc_chunk_counts.get(doc_id, 0),
                doc_char_counts.get(doc_id, 0),
            ])
        print_table(
            "PER-DOCUMENT DETAIL",
            sorted(doc_rows, key=lambda r: r[0]),
            ["Doc ID", "Category", "Chunks", "Chars"],
        )

    # ---- Failed docs ---------------------------------------------------------
    if failed_docs:
        print_table(
            "FAILED DOCUMENTS",
            [[d["id"], d.get("url", ""), d.get("error", "")] for d in failed_docs],
            ["Doc ID", "URL", "Error"],
        )

    # ---- Warnings for missing chunk files ------------------------------------
    missing_chunks = [
        doc["id"] for doc in ok_docs
        if not (chunk_dir / (doc["id"] + ".json")).exists()
    ]
    if missing_chunks:
        print(f"\nWARNING: {len(missing_chunks)} fetched docs have no chunk file yet.")
        print("Run chunk_corpus.py to generate chunks.")
        for mid in missing_chunks:
            print(f"  Missing: {mid}")

    print("\nDone.")


if __name__ == "__main__":
    main()
