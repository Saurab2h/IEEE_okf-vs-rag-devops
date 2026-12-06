"""
Build OKF Bundle: Compiles all 39 documentation corpus sources into structured OKF concept files,
an index.md navigation map, and compilation log.md.
"""

import json
from pathlib import Path
from typing import Any, Dict, List
from src.okf.compiler import OKFCompiler
from src.okf.validator import OKFValidator


def build_okf_bundle(
    chunks_dir: str = "data/corpus_snapshot/chunks",
    output_dir: str = "data/okf_bundle",
    max_chunks: int = 6,
) -> Dict[str, Any]:
    chunks_path = Path(chunks_dir)
    compiler = OKFCompiler(output_dir=output_dir)
    validator = OKFValidator()

    concept_files = sorted(list(chunks_path.glob("*.json")))
    concepts_meta = []
    log_entries = []

    for cfile in concept_files:
        doc_id = cfile.stem
        domain = "kubernetes" if doc_id.startswith("k8s-") else ("docker" if doc_id.startswith("docker-") else "general")
        chunks = json.loads(cfile.read_text())
        if not chunks:
            continue

        first_chunk = chunks[0]
        title = first_chunk.get("source_title", doc_id.replace("-", " ").title())
        source_chunk_ids = [ch.get("chunk_id", f"{doc_id}_c{i:04d}") for i, ch in enumerate(chunks)]

        # Group text into operational markdown sections
        body_parts = [
            f"## Overview\n{title} operational reference and configuration parameters.\n",
            "## Invariants & Rules\n",
        ]
        # Collect non-empty paragraphs (all chunks if max_chunks is None/0, else first max_chunks)
        selected_chunks = chunks[:max_chunks] if max_chunks and max_chunks > 0 else chunks
        for ch in selected_chunks:
            txt = ch.get("text", "").strip()
            if txt:
                body_parts.append(f"{txt}\n")

        body_markdown = "\n".join(body_parts)

        # Generate summary
        summary = f"{domain.capitalize()} operational guide for {title}."

        cpath = compiler.compile_concept(
            concept_id=doc_id,
            title=title,
            domain=domain,
            body_markdown=body_markdown,
            aliases=[doc_id, title.lower()],
            source_chunks=source_chunk_ids,
        )

        concepts_meta.append({
            "concept_id": doc_id,
            "title": title,
            "domain": domain,
            "summary": summary,
            "source_chunks": source_chunk_ids,
        })

        log_entries.append({
            "concept_id": doc_id,
            "domain": domain,
            "chunks_count": len(chunks),
            "filename": f"{doc_id}.okf.md",
            "status": "COMPILED",
        })

    # Compile index.md and log.md
    compiler.compile_index(concepts_meta)
    compiler.compile_log(log_entries)

    # Validate bundle
    valid, errs, stats = validator.validate_bundle(Path(output_dir))
    return {
        "valid": valid,
        "errors": errs,
        "stats": stats,
        "concepts_compiled": len(concepts_meta),
    }


if __name__ == "__main__":
    res = build_okf_bundle()
    print(f"OKF Bundle Built: {res['concepts_compiled']} concepts compiled. Valid: {res['valid']}. Errors: {len(res['errors'])}")
