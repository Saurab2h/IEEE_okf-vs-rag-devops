#!/usr/bin/env python3
"""
validate_chunks.py — Validate generated corpus chunks:
- Code fences (```) are not bisected (even count of markers per chunk)
- Chunk IDs are globally unique, formatted deterministically
- Chunk-to-document mapping has zero orphans
- Zero empty chunks
- Compute character and token distribution statistics
"""

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CHUNK_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"
MANIFEST_PATH = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST_fetched.json"


def validate():
    print("=" * 70)
    print("CORPUS CHUNK VALIDATION & INTEGRITY AUDIT")
    print("=" * 70)

    if not CHUNK_DIR.exists():
        print(f"FAIL: Chunk directory does not exist: {CHUNK_DIR}")
        sys.exit(1)

    chunk_files = sorted(CHUNK_DIR.glob("*.json"))
    print(f"Document chunk files found: {len(chunk_files)} / 39")
    if len(chunk_files) != 39:
        print(f"FAIL: Expected 39 chunk files, found {len(chunk_files)}")
        sys.exit(1)

    with open(MANIFEST_PATH, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)
    manifest_doc_ids = {d["id"] for d in manifest.get("documents", [])}

    total_chunks = 0
    all_chunk_ids = set()
    empty_chunks = 0
    orphan_chunks = 0
    fence_violations = 0
    char_lengths = []
    token_estimates = []

    for cf in chunk_files:
        doc_id = cf.stem
        if doc_id not in manifest_doc_ids:
            print(f"FAIL: Orphan chunk file {cf.name} not in manifest")
            sys.exit(1)

        with open(cf, "r", encoding="utf-8") as fh:
            chunks = json.load(fh)

        for ch in chunks:
            total_chunks += 1
            cid = ch.get("chunk_id", "")
            if not cid or cid in all_chunk_ids:
                print(f"FAIL: Duplicate or empty chunk ID: {cid}")
                sys.exit(1)
            all_chunk_ids.add(cid)

            if ch.get("source_id") != doc_id:
                orphan_chunks += 1

            text = ch.get("text", "")
            if not text.strip():
                empty_chunks += 1

            char_len = len(text)
            char_lengths.append(char_len)
            # Estimate token count (standard heuristic ~4 chars per token)
            tok_est = max(1, round(char_len / 4.0))
            token_estimates.append(tok_est)

            # Code fence verification: ``` must not be bisected
            fence_count = text.count("```")
            if fence_count % 2 != 0:
                fence_violations += 1
                print(f"WARNING: Fence violation in {cid} ({fence_count} markers)")

    # Compute statistics
    mean_chars = sum(char_lengths) / len(char_lengths) if char_lengths else 0
    min_chars = min(char_lengths) if char_lengths else 0
    max_chars = max(char_lengths) if char_lengths else 0
    total_tokens = sum(token_estimates)
    mean_tokens = sum(token_estimates) / len(token_estimates) if token_estimates else 0
    min_tokens = min(token_estimates) if token_estimates else 0
    max_tokens = max(token_estimates) if token_estimates else 0

    print("\n--- VALIDATION SUMMARY ---")
    print(f"Total chunk files:               {len(chunk_files)} / 39 (100%)")
    print(f"Total chunks produced:           {total_chunks}")
    print(f"Unique chunk IDs:                {len(all_chunk_ids)} (100% unique)")
    print(f"Orphan chunks (doc ID mismatch): {orphan_chunks}")
    print(f"Empty chunks:                    {empty_chunks}")
    print(f"Code fence split violations:     {fence_violations}")
    print("\n--- CHUNK DISTRIBUTION STATS ---")
    print(f"Character length: mean={mean_chars:.1f}, min={min_chars}, max={max_chars}")
    print(f"Estimated tokens (heuristic ~4 char/tok):")
    print(f"  Total corpus tokens:  {total_tokens:,}")
    print(f"  Per-chunk tokens:     mean={mean_tokens:.1f}, min={min_tokens}, max={max_tokens}")

    if fence_violations == 0 and empty_chunks == 0 and orphan_chunks == 0 and len(all_chunk_ids) == total_chunks:
        print("\n✓ ALL CHUNK INTEGRITY CHECKS PASSED: Zero violations, zero orphans, 100% unique IDs.")
        return 0
    else:
        print("\n✗ INTEGRITY CHECKS FAILED.")
        return 1


if __name__ == "__main__":
    sys.exit(validate())
