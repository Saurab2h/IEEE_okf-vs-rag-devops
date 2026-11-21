#!/usr/bin/env python3
"""
chunk_corpus.py — Chunk fetched corpus documents into overlapping windows with
code-fence and YAML block boundary protection.

Deterministic and reproducible across runs.
"""

import argparse
import hashlib
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Dict, Any, Tuple

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = REPO_ROOT / "configs" / "chunking.yaml"
DEFAULT_MANIFEST = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST_fetched.json"
DEFAULT_RAW_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "raw"
DEFAULT_CHUNK_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"

DEFAULT_CHUNK_SIZE = 1000
DEFAULT_OVERLAP = 150
DEFAULT_MIN_CHARS = 50

CONTAINER_SKIP_TAGS = {
    "script", "style", "nav", "header", "footer", "aside",
    "noscript", "head",
}

BLOCK_TAGS = {
    "p", "div", "h1", "h2", "h3", "h4", "h5", "h6",
    "li", "tr", "br", "blockquote", "section", "article",
    "main", "ul", "ol", "table", "dt", "dd",
}


def load_config(config_path: Path) -> Dict[str, Any]:
    """Load chunking parameters from yaml if available, else json or defaults."""
    if not config_path.exists():
        return {}
    if HAS_YAML:
        with open(config_path, "r", encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {}
    else:
        # Minimal parser for flat YAML
        cfg = {}
        for line in config_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and ":" in line:
                k, v = line.split(":", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if v.isdigit():
                    v = int(v)
                cfg[k] = v
        return cfg


class _DevOpsTextExtractor(HTMLParser):
    """HTML-to-text converter preserving code fences and skipping non-content tags."""

    def __init__(self, skip_tags: set = None):
        super().__init__(convert_charrefs=True)
        self.skip_tags = skip_tags or CONTAINER_SKIP_TAGS
        self._parts: List[str] = []
        self._skip_stack: List[str] = []
        self._in_pre: bool = False

    def handle_starttag(self, tag: str, attrs) -> None:
        tag = tag.lower()
        if tag in self.skip_tags:
            self._skip_stack.append(tag)
        elif not self._skip_stack:
            if tag == "pre":
                self._in_pre = True
                self._parts.append("\n```\n")
            elif tag in BLOCK_TAGS:
                self._parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if self._skip_stack and self._skip_stack[-1] == tag:
            self._skip_stack.pop()
        elif not self._skip_stack:
            if tag == "pre":
                self._in_pre = False
                self._parts.append("\n```\n")
            elif tag in BLOCK_TAGS:
                self._parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self._skip_stack:
            self._parts.append(data)

    def get_text(self) -> str:
        raw = "".join(self._parts)
        # Collapse multiple spaces on non-code lines while preserving newlines
        lines = raw.split("\n")
        cleaned_lines = []
        in_code = False
        for line in lines:
            if line.strip().startswith("```"):
                in_code = not in_code
                cleaned_lines.append(line.strip())
            elif in_code:
                # Keep code/YAML indentation
                cleaned_lines.append(line)
            else:
                # Clean narrative text
                cleaned = re.sub(r"[ \t]+", " ", line).strip()
                cleaned_lines.append(cleaned)
        text = "\n".join(cleaned_lines)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()


def html_to_text(raw_bytes: bytes, skip_tags: set = None) -> str:
    """Convert raw HTML bytes to clean Markdown text with preserved code fences."""
    try:
        html_str = raw_bytes.decode("utf-8", errors="replace")
    except Exception:
        html_str = raw_bytes.decode("latin-1", errors="replace")
    extractor = _DevOpsTextExtractor(skip_tags=skip_tags)
    extractor.feed(html_str)
    return extractor.get_text()


def find_fence_spans(text: str) -> List[Tuple[int, int]]:
    """Find all [start, end] char spans of code fences (```...```)."""
    pattern = re.compile(r"```[\s\S]*?```")
    spans = []
    for match in pattern.finditer(text):
        spans.append((match.start(), match.end()))
    return spans


def chunk_text(
    text: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    overlap: int = DEFAULT_OVERLAP,
    min_chars: int = DEFAULT_MIN_CHARS,
    respect_code_fences: bool = True,
) -> List[Dict[str, Any]]:
    """
    Sliding-window chunking that guarantees code fences and YAML blocks are never split.
    Uses atomic segment packing where code fences (```...```) are treated as indivisible units.
    """
    chunks = []
    length = len(text)
    if length == 0:
        return chunks

    if not respect_code_fences:
        # Fallback naive character sliding window
        start = 0
        while start < length:
            end = min(start + chunk_size, length)
            c = text[start:end].strip()
            if len(c) >= min_chars:
                chunks.append({"text": c, "char_start": start, "char_end": end})
            if end >= length:
                break
            start = max(start + 1, end - overlap)
        return chunks

    # 1. Parse text into atomic segments: code fence blocks and text paragraphs
    fence_pattern = re.compile(r"```[\s\S]*?```")
    segments = []  # list of (is_code, text_segment, char_start, char_end)
    last_pos = 0

    for match in fence_pattern.finditer(text):
        m_start, m_end = match.start(), match.end()
        if m_start > last_pos:
            # Non-code text before the fence: split by double newlines into paragraphs
            sub = text[last_pos:m_start]
            p_pos = last_pos
            for para in re.split(r"(\n\n+)", sub):
                if para:
                    segments.append((False, para, p_pos, p_pos + len(para)))
                    p_pos += len(para)
        # The code fence itself (indivisible block)
        segments.append((True, match.group(0), m_start, m_end))
        last_pos = m_end

    if last_pos < length:
        sub = text[last_pos:]
        p_pos = last_pos
        for para in re.split(r"(\n\n+)", sub):
            if para:
                segments.append((False, para, p_pos, p_pos + len(para)))
                p_pos += len(para)

    # 2. Accumulate atomic segments into chunks
    curr_segments = []
    curr_len = 0
    seg_idx = 0

    while seg_idx < len(segments):
        is_code, seg_str, s_start, s_end = segments[seg_idx]
        seg_len = len(seg_str)

        # If adding this segment exceeds chunk_size and we already have content:
        if curr_len + seg_len > chunk_size and curr_segments:
            # Emit current chunk
            c_text = "".join(s[1] for s in curr_segments).strip()
            c_start = curr_segments[0][2]
            c_end = curr_segments[-1][3]
            if len(c_text) >= min_chars:
                chunks.append({
                    "text": c_text,
                    "char_start": c_start,
                    "char_end": c_end,
                })

            # Calculate overlap: rewind segments up to overlap character count
            # but NEVER start inside a code fence
            overlap_accum = 0
            rewind_count = 0
            for prev_seg in reversed(curr_segments):
                # Don't overlap with a large code fence
                if prev_seg[0] and len(prev_seg[1]) > overlap:
                    break
                if overlap_accum + len(prev_seg[1]) <= overlap:
                    overlap_accum += len(prev_seg[1])
                    rewind_count += 1
                else:
                    break

            if rewind_count > 0:
                curr_segments = curr_segments[-rewind_count:]
                curr_len = sum(len(s[1]) for s in curr_segments)
            else:
                curr_segments = []
                curr_len = 0

        # Append current segment
        curr_segments.append((is_code, seg_str, s_start, s_end))
        curr_len += seg_len
        seg_idx += 1

    # Emit final remaining chunk
    if curr_segments:
        c_text = "".join(s[1] for s in curr_segments).strip()
        c_start = curr_segments[0][2]
        c_end = curr_segments[-1][3]
        if len(c_text) >= min_chars:
            chunks.append({
                "text": c_text,
                "char_start": c_start,
                "char_end": c_end,
            })

    return chunks


def verify_manifest_files(manifest: Dict[str, Any], raw_dir: Path) -> Tuple[bool, List[str]]:
    """Verify each file declared in manifest exists, matches size, SHA-256, and license."""
    errors = []
    documents = manifest.get("documents", [])
    for doc in documents:
        doc_id = doc["id"]
        status = doc.get("status")
        if status != "ok":
            continue
        raw_file = doc.get("raw_file")
        if not raw_file:
            errors.append(f"{doc_id}: Missing raw_file declaration")
            continue
        path = REPO_ROOT / raw_file
        if not path.exists():
            path = raw_dir / f"{doc_id}.html"
            if not path.exists():
                errors.append(f"{doc_id}: File not found at {path}")
                continue

        # Check size
        expected_size = doc.get("size_bytes")
        actual_size = path.stat().st_size
        if expected_size is not None and expected_size != actual_size:
            errors.append(f"{doc_id}: Size mismatch (expected {expected_size}, got {actual_size})")

        # Check SHA-256
        expected_sha = doc.get("sha256")
        if expected_sha:
            computed_sha = hashlib.sha256(path.read_bytes()).hexdigest()
            if computed_sha != expected_sha:
                errors.append(f"{doc_id}: SHA-256 mismatch (expected {expected_sha}, got {computed_sha})")

        # Check license in provenance
        prov = doc.get("provenance", {})
        license_name = prov.get("license_name")
        if not license_name:
            errors.append(f"{doc_id}: Missing license metadata in provenance")

    return (len(errors) == 0, errors)


def run_chunking(
    config_path: Path = DEFAULT_CONFIG,
    force: bool = False,
) -> Tuple[int, int, List[str]]:
    """Run deterministic chunking on all manifest documents."""
    cfg = load_config(config_path)
    chunk_params = cfg.get("chunking_parameters", {})
    paths = cfg.get("paths", {})

    chunk_size = chunk_params.get("chunk_size_chars", DEFAULT_CHUNK_SIZE)
    overlap = chunk_params.get("overlap_chars", DEFAULT_OVERLAP)
    min_chars = chunk_params.get("min_chunk_chars", DEFAULT_MIN_CHARS)
    respect_fences = chunk_params.get("respect_code_fences", True)
    skip_tags = set(chunk_params.get("container_skip_tags", CONTAINER_SKIP_TAGS))

    manifest_path = Path(paths.get("manifest", str(DEFAULT_MANIFEST)))
    if not manifest_path.is_absolute():
        manifest_path = REPO_ROOT / manifest_path

    raw_dir = Path(paths.get("raw_dir", str(DEFAULT_RAW_DIR)))
    if not raw_dir.is_absolute():
        raw_dir = REPO_ROOT / raw_dir

    out_dir = Path(paths.get("out_dir", str(DEFAULT_CHUNK_DIR)))
    if not out_dir.is_absolute():
        out_dir = REPO_ROOT / out_dir

    out_dir.mkdir(parents=True, exist_ok=True)

    if not manifest_path.exists():
        raise FileNotFoundError(f"Manifest not found: {manifest_path}")

    with open(manifest_path, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)

    # 1. Pre-verification of all files
    ok, errors = verify_manifest_files(manifest, raw_dir)
    if not ok:
        raise ValueError(f"Corpus pre-verification failed with {len(errors)} errors:\n" + "\n".join(errors[:10]))

    documents = manifest.get("documents", [])
    snapshot_date = manifest.get("snapshot_start", "2026-11-21")[:10]

    total_chunks = 0
    docs_processed = 0
    chunk_files_written = []

    # Sort documents deterministically by ID
    for doc in sorted(documents, key=lambda d: d["id"]):
        doc_id = doc["id"]
        if doc.get("status") != "ok":
            continue

        raw_file = doc.get("raw_file")
        raw_path = REPO_ROOT / raw_file if raw_file else raw_dir / f"{doc_id}.html"
        if not raw_path.exists():
            raw_path = raw_dir / f"{doc_id}.html"

        out_path = out_dir / f"{doc_id}.json"
        if not force and out_path.exists():
            with open(out_path, "r", encoding="utf-8") as fh:
                existing = json.load(fh)
            total_chunks += len(existing)
            docs_processed += 1
            chunk_files_written.append(str(out_path))
            continue

        raw_bytes = raw_path.read_bytes()
        plain_text = html_to_text(raw_bytes, skip_tags=skip_tags)
        raw_chunks = chunk_text(
            plain_text,
            chunk_size=chunk_size,
            overlap=overlap,
            min_chars=min_chars,
            respect_code_fences=respect_fences,
        )

        chunk_objects = []
        for idx, ch in enumerate(raw_chunks):
            chunk_id = f"{doc_id}_c{idx:04d}"
            chunk_obj = {
                "chunk_id": chunk_id,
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

        total_chunks += len(chunk_objects)
        docs_processed += 1
        chunk_files_written.append(str(out_path))

    return (docs_processed, total_chunks, chunk_files_written)


def main():
    parser = argparse.ArgumentParser(description="Deterministic chunking for corpus documents")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Path to chunking.yaml")
    parser.add_argument("--force", action="store_true", help="Force overwrite existing chunk files")
    args = parser.parse_args()

    docs, chunks, files = run_chunking(Path(args.config), force=args.force)
    print(f"Successfully processed {docs} documents -> {chunks} total chunks.")


if __name__ == "__main__":
    main()
