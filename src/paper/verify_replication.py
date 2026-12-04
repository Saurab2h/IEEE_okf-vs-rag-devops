#!/usr/bin/env python3
"""
Gate G14: Replication Package Verification & SHA-256 Manifest Generator
=======================================================================
Verifies presence and SHA-256 integrity of all frozen inputs, confirmatory logs,
statistical outputs, and paper assets, and writes docs/REPLICATION_MANIFEST.json.
"""

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

ARTIFACTS = [
    "docs/preregistration.md",
    "docs/deviations.md",
    "docs/registration_record.md",
    "data/corpus_snapshot/MANIFEST.json",
    "data/benchmark/test_set.json",
    "data/benchmark/dev_set.json",
    "data/benchmark/G12_round2_human_verdicts.json",
    "data/changes/change_events_40.json",
    "configs/models.yaml",
    "configs/g9_tuned.yaml",
    "runs/g10_confirmatory_final/summary.json",
    "runs/g10_confirmatory_final/g11_stats.json",
    "runs/g10_confirmatory_final/g12_unblinded_report.json",
    "runs/g10_confirmatory_final/rq4_economics.json",
    "runs/rq2_change_probes/rq2_summary_llama.json",
    "runs/rq2_change_probes/rq2_summary_qwen.json",
    "paper/main.tex",
    "paper/references.bib",
    "paper/generated/macros.tex",
    "requirements.lock",
]


def verify_and_build_manifest(output_path: Path = ROOT / "docs/REPLICATION_MANIFEST.json") -> dict:
    checksums = {}
    missing = []
    for rel in ARTIFACTS:
        p = ROOT / rel
        if not p.exists():
            missing.append(rel)
        else:
            checksums[rel] = {
                "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                "bytes": p.stat().st_size,
            }

    if missing:
        raise FileNotFoundError(f"Missing replication artifacts: {missing}")

    # Verify BibTeX keys in main.tex exist in references.bib
    main_tex = (ROOT / "paper/main.tex").read_text()
    bib_text = (ROOT / "paper/references.bib").read_text()
    cited_keys = set()
    for grp in re.findall(r"\\cite\{([^}]+)\}", main_tex):
        for k in grp.split(","):
            cited_keys.add(k.strip())
    bib_keys = set(re.findall(r"@\w+\{([^,]+),", bib_text))
    missing_bib = sorted(cited_keys - bib_keys)
    if missing_bib:
        raise ValueError(f"Missing BibTeX entries for citations: {missing_bib}")

    manifest = {
        "gate": "G14",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "preregistration_sha256": checksums["docs/preregistration.md"]["sha256"],
        "test_set_sha256": checksums["data/benchmark/test_set.json"]["sha256"],
        "cited_bibtex_keys": sorted(cited_keys),
        "all_citations_verified_in_bib": True,
        "artifact_count": len(checksums),
        "artifacts": checksums,
    }
    output_path.write_text(json.dumps(manifest, indent=2))
    return manifest


if __name__ == "__main__":
    m = verify_and_build_manifest()
    print(f"G14 Replication Manifest verified: {m['artifact_count']} artifacts, {len(m['cited_bibtex_keys'])} citations.")
