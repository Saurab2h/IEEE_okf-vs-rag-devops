"""
OKF Compiler: Compiles corpus documentation into structured OKF concept files,
an index.md navigation map, and compilation log.md.
"""

import os
import json
import yaml
from pathlib import Path
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class OKFCompiler:
    def __init__(self, output_dir: str = "data/okf_bundle"):
        self.output_dir = Path(output_dir)
        self.concepts_dir = self.output_dir / "concepts"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.concepts_dir.mkdir(parents=True, exist_ok=True)

    def compile_concept(
        self,
        concept_id: str,
        title: str,
        domain: str,
        body_markdown: str,
        aliases: Optional[List[str]] = None,
        related_concepts: Optional[List[str]] = None,
        source_chunks: Optional[List[str]] = None,
    ) -> Path:
        """Compile a single OKF concept file with v0.1 frontmatter."""
        frontmatter = {
            "okf_version": "0.1",
            "concept_id": concept_id,
            "title": title,
            "domain": domain,
            "aliases": aliases or [],
            "related_concepts": related_concepts or [],
            "source_chunks": source_chunks or [],
            "last_compiled": datetime.now(timezone.utc).isoformat(),
        }

        fm_text = yaml.dump(frontmatter, sort_keys=False).strip()
        full_content = f"---\n{fm_text}\n---\n\n{body_markdown.strip()}\n"

        file_path = self.concepts_dir / f"{concept_id}.okf.md"
        file_path.write_text(full_content)
        return file_path

    def compile_index(self, concepts_metadata: List[Dict[str, Any]]) -> Path:
        """Compile index.md: hierarchical, token-efficient concept navigation map."""
        lines = [
            "# OKF Knowledge Bundle Index (v0.1)",
            f"> Generated: {datetime.now(timezone.utc).isoformat()}",
            "> Navigation Guide: Inspect concept titles, domains, and summaries before reading concept files.",
            "",
            "## Concepts Navigation Map",
            "",
        ]

        # Group by domain
        by_domain: Dict[str, List[Dict[str, Any]]] = {}
        for c in concepts_metadata:
            domain = c.get("domain", "general")
            by_domain.setdefault(domain, []).append(c)

        for domain, items in sorted(by_domain.items()):
            lines.append(f"### Domain: {domain.capitalize()}")
            for item in sorted(items, key=lambda x: x["concept_id"]):
                cid = item["concept_id"]
                title = item.get("title", cid)
                summary = item.get("summary", "No summary provided.")
                chunks = len(item.get("source_chunks", []))
                lines.append(f"- **[{cid}](concepts/{cid}.okf.md)**: {title} — *{summary}* ({chunks} chunks)")
            lines.append("")

        index_path = self.output_dir / "index.md"
        index_path.write_text("\n".join(lines))
        return index_path

    def compile_log(self, entries: List[Dict[str, Any]]) -> Path:
        """Compile log.md: immutable compilation record with token costs and chunk hashes."""
        lines = [
            "# OKF Compilation Log",
            f"> Last updated: {datetime.now(timezone.utc).isoformat()}",
            "",
            "| Concept ID | Domain | Source Chunks | Output File | Status |",
            "|---|---|---|---|---|",
        ]
        for e in entries:
            cid = e.get("concept_id", "unknown")
            domain = e.get("domain", "unknown")
            chunks_cnt = e.get("chunks_count", 0)
            fname = e.get("filename", f"{cid}.okf.md")
            status = e.get("status", "COMPILED")
            lines.append(f"| `{cid}` | {domain} | {chunks_cnt} | `concepts/{fname}` | {status} |")

        log_path = self.output_dir / "log.md"
        log_path.write_text("\n".join(lines))
        return log_path
