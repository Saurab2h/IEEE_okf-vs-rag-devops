"""
OKF Validator: Validates OKF concept files and index.md against OKF v0.1 specification.
"""

import re
import yaml
from pathlib import Path
from typing import Dict, List, Tuple, Any


class OKFValidator:
    REQUIRED_FRONTMATTER_FIELDS = {
        "okf_version",
        "concept_id",
        "title",
        "domain",
        "source_chunks",
    }

    def validate_file(self, file_path: Path) -> Tuple[bool, List[str], Dict[str, Any]]:
        """Validate a single .okf.md file."""
        errors = []
        metadata: Dict[str, Any] = {}

        if not file_path.exists():
            return False, [f"File {file_path} does not exist."], metadata

        text = file_path.read_text()
        if not text.startswith("---"):
            return False, ["Missing YAML frontmatter starting marker '---'."], metadata

        parts = text.split("---", 2)
        if len(parts) < 3:
            return False, ["Malformed YAML frontmatter (missing closing '---')."], metadata

        fm_str = parts[1]
        body = parts[2].strip()

        try:
            metadata = yaml.safe_load(fm_str) or {}
        except Exception as e:
            return False, [f"YAML parsing error: {e}"], metadata

        # Check required fields
        missing = self.REQUIRED_FRONTMATTER_FIELDS - set(metadata.keys())
        if missing:
            errors.append(f"Missing required frontmatter fields: {sorted(missing)}")

        if metadata.get("okf_version") != "0.1":
            errors.append(f"Unsupported okf_version: '{metadata.get('okf_version')}'. Expected '0.1'.")

        if not isinstance(metadata.get("source_chunks"), list):
            errors.append("Field 'source_chunks' must be a list of string chunk IDs.")

        if not body:
            errors.append("Empty concept markdown body.")

        return len(errors) == 0, errors, metadata

    def validate_bundle(self, bundle_dir: Path) -> Tuple[bool, List[str], Dict[str, Any]]:
        """Validate entire OKF bundle including index.md and cross-references."""
        errors = []
        bundle_stats = {"concepts_count": 0, "valid_concepts": 0}

        index_file = bundle_dir / "index.md"
        if not index_file.exists():
            errors.append("Missing index.md in OKF bundle root.")

        concepts_dir = bundle_dir / "concepts"
        if not concepts_dir.exists():
            errors.append("Missing concepts/ directory in OKF bundle root.")
            return False, errors, bundle_stats

        concept_files = list(concepts_dir.glob("*.okf.md"))
        bundle_stats["concepts_count"] = len(concept_files)

        all_concept_ids = set()
        for cfile in concept_files:
            valid, errs, meta = self.validate_file(cfile)
            if not valid:
                errors.extend([f"{cfile.name}: {e}" for e in errs])
            else:
                bundle_stats["valid_concepts"] += 1
                all_concept_ids.add(meta.get("concept_id"))

        # Check index.md references
        if index_file.exists():
            index_text = index_file.read_text()
            for cid in all_concept_ids:
                if cid not in index_text:
                    errors.append(f"Concept '{cid}' not referenced in index.md.")

        return len(errors) == 0, errors, bundle_stats
