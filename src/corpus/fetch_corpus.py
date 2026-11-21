#!/usr/bin/env python3
"""
fetch_corpus.py — Fetch documentation pages listed in MANIFEST.json.

Usage:
    python src/corpus/fetch_corpus.py [--manifest PATH] [--out-dir PATH]

Saves raw HTML to data/corpus_snapshot/raw/<id>.html
Writes data/corpus_snapshot/MANIFEST_fetched.json with SHA-256 hashes and
fetch timestamps. Supports checkpoint/resume: already-fetched documents are
skipped if the raw file exists and is non-empty.

This script is designed to be run by the human researcher (not the agent) to
avoid long in-agent network fetches (per AGENTS.md contract).
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

try:
    import requests
except ImportError:
    print("ERROR: 'requests' not found. Activate venv: source .venv/bin/activate", file=sys.stderr)
    sys.exit(1)

# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST.json"
DEFAULT_RAW_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "raw"
DEFAULT_OUT_MANIFEST = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST_fetched.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; OKF-corpus-fetcher/1.0; "
        "academic-research; +https://github.com/research/okf-rag-study)"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}
TIMEOUT_SECONDS = 30
RETRY_DELAYS = [2, 5, 10]  # seconds between retries


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_url(url: str, retries: int = 3) -> bytes:
    """Fetch a URL with retries. Returns raw bytes of response content."""
    last_exc = None
    for attempt, delay in enumerate([0] + RETRY_DELAYS[:retries - 1]):
        if delay:
            print(f"  Retry {attempt} after {delay}s ...", flush=True)
            time.sleep(delay)
        try:
            resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT_SECONDS)
            resp.raise_for_status()
            return resp.content
        except requests.RequestException as exc:
            last_exc = exc
            print(f"  Attempt {attempt + 1} failed: {exc}", flush=True)
    raise last_exc


def safe_filename(doc_id: str, fetch_method: str) -> str:
    ext = ".html" if "html" in fetch_method else ".txt"
    return doc_id + ext


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch corpus documents from MANIFEST.json")
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST), help="Path to MANIFEST.json")
    parser.add_argument("--out-dir", default=str(DEFAULT_RAW_DIR), help="Directory for raw files")
    parser.add_argument("--out-manifest", default=str(DEFAULT_OUT_MANIFEST),
                        help="Path for output MANIFEST_fetched.json")
    parser.add_argument("--delay", type=float, default=1.5,
                        help="Polite delay between requests in seconds (default: 1.5)")
    parser.add_argument("--force", action="store_true",
                        help="Re-fetch even if file already exists (disable checkpoint/resume)")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    out_dir = Path(args.out_dir)
    out_manifest_path = Path(args.out_manifest)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Load manifest
    with open(manifest_path, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)

    documents = manifest["documents"]
    snapshot_start = datetime.now(timezone.utc).isoformat()
    print(f"Corpus fetch started at {snapshot_start}")
    print(f"Total documents planned: {len(documents)}")
    print(f"Output directory: {out_dir}")
    print(f"Checkpoint/resume: {'DISABLED (--force)' if args.force else 'ENABLED'}")
    print("-" * 70)

    # Load existing fetched manifest for checkpoint/resume
    fetched_records: dict = {}
    if out_manifest_path.exists() and not args.force:
        with open(out_manifest_path, "r", encoding="utf-8") as fh:
            existing = json.load(fh)
        for rec in existing.get("documents", []):
            fetched_records[rec["id"]] = rec
        print(f"Loaded {len(fetched_records)} previously fetched records for checkpoint/resume.")

    results = []
    skipped = 0
    fetched = 0
    failed = 0

    for doc in documents:
        doc_id = doc["id"]
        url = doc["url"]
        fetch_method = doc.get("fetch_method", "requests_html")
        filename = safe_filename(doc_id, fetch_method)
        out_path = out_dir / filename

        # Checkpoint/resume: skip if already fetched and file is non-empty
        if not args.force and doc_id in fetched_records and out_path.exists() and out_path.stat().st_size > 0:
            print(f"[SKIP] {doc_id} — already fetched ({out_path.stat().st_size} bytes)")
            rec = fetched_records[doc_id]
            # Ensure provenance from manifest is attached/updated on existing records
            if "provenance" in doc:
                rec["provenance"] = doc["provenance"]
            results.append(rec)
            skipped += 1
            continue

        print(f"[FETCH] {doc_id}: {url}", flush=True)
        try:
            content = fetch_url(url)
            with open(out_path, "wb") as fh:
                fh.write(content)
            checksum = sha256_file(out_path)
            fetch_ts = datetime.now(timezone.utc).isoformat()
            record = {
                "id": doc_id,
                "title": doc["title"],
                "url": url,
                "category": doc["category"],
                "version_range": doc["version_range"],
                "fetch_method": fetch_method,
                "provenance": doc.get("provenance", {}),
                "raw_file": str(out_path.relative_to(REPO_ROOT)),
                "size_bytes": out_path.stat().st_size,
                "sha256": checksum,
                "fetch_timestamp": fetch_ts,
                "status": "ok",
                "error": None,
            }
            print(f"  OK — {out_path.stat().st_size} bytes, sha256={checksum[:16]}...")
            fetched += 1
        except Exception as exc:
            print(f"  FAILED: {exc}", file=sys.stderr)
            record = {
                "id": doc_id,
                "title": doc["title"],
                "url": url,
                "category": doc["category"],
                "version_range": doc["version_range"],
                "fetch_method": fetch_method,
                "raw_file": None,
                "size_bytes": 0,
                "sha256": None,
                "fetch_timestamp": datetime.now(timezone.utc).isoformat(),
                "status": "failed",
                "error": str(exc),
            }
            failed += 1

        results.append(record)
        fetched_records[doc_id] = record

        # Write checkpoint after every document
        snapshot_manifest = {
            "schema_version": manifest.get("schema_version", "1.1"),
            "domain": manifest.get("domain", ""),
            "provenance_summary": manifest.get("provenance_summary", {}),
            "snapshot_start": snapshot_start,
            "snapshot_end": "IN_PROGRESS",
            "fetch_summary": {
                "total_planned": len(documents),
                "fetched": fetched,
                "skipped": skipped,
                "failed": failed,
            },
            "documents": results,
        }
        with open(out_manifest_path, "w", encoding="utf-8") as fh:
            json.dump(snapshot_manifest, fh, indent=2)

        # Polite delay between requests
        if fetched > 0 or failed > 0:
            time.sleep(args.delay)

    # Final manifest write
    snapshot_end = datetime.now(timezone.utc).isoformat()
    snapshot_manifest["snapshot_end"] = snapshot_end
    snapshot_manifest["fetch_summary"] = {
        "total_planned": len(documents),
        "fetched": fetched,
        "skipped": skipped,
        "failed": failed,
    }
    with open(out_manifest_path, "w", encoding="utf-8") as fh:
        json.dump(snapshot_manifest, fh, indent=2)

    print("-" * 70)
    print(f"Fetch complete. End: {snapshot_end}")
    print(f"  Fetched:  {fetched}")
    print(f"  Skipped:  {skipped} (checkpoint/resume)")
    print(f"  Failed:   {failed}")
    print(f"Output manifest: {out_manifest_path}")
    if failed > 0:
        print(f"\nWARNING: {failed} documents failed. Re-run to retry (checkpoint/resume active).")
        sys.exit(1)


if __name__ == "__main__":
    main()
