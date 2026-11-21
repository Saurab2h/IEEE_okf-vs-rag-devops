#!/usr/bin/env python3
"""
chunk_corpus.py — Chunk fetched corpus documents into overlapping windows.

Usage:
    python src/corpus/chunk_corpus.py [--manifest PATH] [--raw-dir PATH] [--out-dir PATH]

Reads raw HTML/text files listed in MANIFEST_fetched.json.
Strips HTML to plain text using the stdlib html.parser (no external deps).
Chunks into 1000-character windows with 150-character overlap (character-level
sliding window).

Output: data/corpus_snapshot/chunks/<source_id>.json
Each chunk JSON file is a list of chunk objects with schema:
  {chunk_id, source_id, text, char_start, char_end, source_title,
   source_url, version_range, snapshot_date}

Requires only stdlib + json (no external deps beyond what's in requirements.lock).
"""

import argparse
import html
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Dict, Any

# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST_fetched.json"
DEFAULT_RAW_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "raw"
DEFAULT_CHUNK_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"

CHUNK_SIZE = 1000      # characters
CHUNK_OVERLAP = 150    # characters
MIN_CHUNK_CHARS = 50   # discard chunks shorter than this (likely navigation artifacts)

# HTML tags whose inner content we completely skip
SKIP_TAGS = {
    "script", "style", "nav", "header", "footer", "aside",
    "noscript", "meta", "link", "head",
}


# ---------------------------------------------------------------------------
# HTML → plain-text stripper
# ---------------------------------------------------------------------------

class _TextExtractor(HTMLParser):
    """Minimal HTML-to-text converter using stdlib only."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self._parts: List[str] = []
        self._skip_depth: int = 0
        self._skip_tag: str = ""

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in SKIP_TAGS:
            self._skip_depth += 1
        # Insert newline around block-level tags for readability
        if tag in {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6",
                   "li", "tr", "br", "blockquote", "pre", "code",
                   "section", "article", "main", "ul", "ol", "table"}:
            self._parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        if tag in {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6",
                   "li", "tr", "br", "blockquote", "pre", "code",
                   "section", "article", "main", "ul", "ol", "table"}:
            self._parts.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._parts.append(data)

    def get_text(self) -> str:
        raw = "".join(self._parts)
        # Collapse runs of whitespace/newlines
        raw = re.sub(r"[ \t]+", " ", raw)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        return raw.strip()


def html_to_text(raw_bytes: bytes) -> str:
    """Convert raw HTML bytes to plain text."""
    try:
        text = raw_bytes.decode("utf-8", errors="replace")
    except Exception:
        text = raw_bytes.decode("latin-1", errors="replace")
    extractor = _TextExtractor()
    try:
        extractor.feed(text)
        return extractor.get_text()
    except Exception:
        # Fallback: strip all tags with regex
        no_tags = re.sub(r"<[^>]+>", " ", text)
        return re.sub(r"\s+", " ", no_tags).strip()


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------

def chunk_text(
    text: str,
    chunk_size: int = CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP,
) -> List[Dict[str, Any]]:
    """Sliding-window character-level chunking."""
    chunks = []
    start = 0
    length = len(text)
    while start < length:
        end = min(start + chunk_size, length)
        chunk_text_str = text[start:end]
        if len(chunk_text_str.strip()) >= MIN_CHUNK_CHARS:
            chunks.append({"text": chunk_text_str, "char_start": start, "char_end": end})
        if end >= length:
            break
        start = end - overlap  # slide back by overlap
    return chunks


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Chunk fetched corpus documents")
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST),
                        help="Path to MANIFEST_fetched.json")
    parser.add_argument("--raw-dir", default=str(DEFAULT_RAW_DIR),
                        help="Directory containing raw fetched files")
    parser.add_argument("--out-dir", default=str(DEFAULT_CHUNK_DIR),
                        help="Output directory for chunk JSON files")
    parser.add_argument("--chunk-size", type=int, default=CHUNK_SIZE,
                        help=f"Chunk size in characters (default: {CHUNK_SIZE})")
    parser.add_argument("--overlap", type=int, default=CHUNK_OVERLAP,
                        help=f"Overlap in characters (default: {CHUNK_OVERLAP})")
    parser.add_argument("--force", action="store_true",
                        help="Re-chunk even if output file already exists")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    raw_dir = Path(args.raw_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if not manifest_path.exists():
        print(f"ERROR: Manifest not found: {manifest_path}", file=sys.stderr)
        print("Run fetch_corpus.py first.", file=sys.stderr)
        sys.exit(1)

    with open(manifest_path, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)

    documents = manifest.get("documents", [])
    snapshot_date = manifest.get("snapshot_start", "UNKNOWN")[:10]  # YYYY-MM-DD

    print(f"Chunking corpus — snapshot date: {snapshot_date}")
    print(f"Chunk size: {args.chunk_size} chars, overlap: {args.overlap} chars")
    print(f"Input raw dir: {raw_dir}")
    print(f"Output chunk dir: {out_dir}")
    print("-" * 70)

    total_chunks = 0
    skipped = 0
    errors = 0

    for doc in documents:
        doc_id = doc["id"]
        status = doc.get("status", "ok")
        raw_file = doc.get("raw_file")

        if status != "ok" or not raw_file:
            print(f"[SKIP] {doc_id} — fetch status={status}")
            skipped += 1
            continue

        raw_path = REPO_ROOT / raw_file
        if not raw_path.exists():
            # Also try raw_dir/<id>.html
            alt = raw_dir / (doc_id + ".html")
            if alt.exists():
                raw_path = alt
            else:
                print(f"[MISSING] {doc_id} — raw file not found: {raw_path}")
                errors += 1
                continue

        out_path = out_dir / (doc_id + ".json")
        if not args.force and out_path.exists():
            with open(out_path, "r", encoding="utf-8") as fh:
                existing = json.load(fh)
            print(f"[SKIP] {doc_id} — already chunked ({len(existing)} chunks)")
            total_chunks += len(existing)
            skipped += 1
            continue

        print(f"[CHUNK] {doc_id}: {raw_path.name}", end=" ", flush=True)
        try:
            raw_bytes = raw_path.read_bytes()
            fetch_method = doc.get("fetch_method", "requests_html")
            if "html" in fetch_method:
                plain_text = html_to_text(raw_bytes)
            else:
                plain_text = raw_bytes.decode("utf-8", errors="replace")

            raw_chunks = chunk_text(plain_text, args.chunk_size, args.overlap)
            chunk_objects = []
            for idx, ch in enumerate(raw_chunks):
                chunk_obj = {
                    "chunk_id": f"{doc_id}_c{idx:04d}",
                    "source_id": doc_id,
                    "text": ch["text"],
                    "char_start": ch["char_start"],
                    "char_end": ch["char_end"],
                    "source_title": doc.get("title", ""),
                    "source_url": doc.get("url", ""),
                    "version_range": doc.get("version_range", ""),
                    "snapshot_date": snapshot_date,
                }
                chunk_objects.append(chunk_obj)

            with open(out_path, "w", encoding="utf-8") as fh:
                json.dump(chunk_objects, fh, indent=2, ensure_ascii=False)

            print(f"→ {len(chunk_objects)} chunks, {len(plain_text)} chars")
            total_chunks += len(chunk_objects)
        except Exception as exc:
            print(f"\n  ERROR: {exc}", file=sys.stderr)
            errors += 1

    print("-" * 70)
    print(f"Chunking complete.")
    print(f"  Total chunks produced: {total_chunks}")
    print(f"  Skipped (already done): {skipped}")
    print(f"  Errors: {errors}")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
