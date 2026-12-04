"""
OKF Linter: Checks style, token length budgets, heading hierarchies, and code fence integrity.
"""

from pathlib import Path
from typing import Dict, List, Tuple


class OKFLinter:
    def __init__(self, max_body_tokens: int = 1500):
        self.max_body_tokens = max_body_tokens

    def lint_file(self, file_path: Path) -> Tuple[bool, List[str]]:
        warnings = []
        if not file_path.exists():
            return False, [f"File {file_path} not found."]

        text = file_path.read_text()
        parts = text.split("---", 2)
        body = parts[2] if len(parts) >= 3 else text

        # Check code fence balance
        fence_count = body.count("```")
        if fence_count % 2 != 0:
            warnings.append(f"Unbalanced code fences (count={fence_count}).")

        # Rough token approximation (1 word ~ 1.3 tokens)
        words = len(body.split())
        est_tokens = int(words * 1.3)
        if est_tokens > self.max_body_tokens:
            warnings.append(f"Concept body token count ({est_tokens}) exceeds budget ({self.max_body_tokens}).")

        # Heading hierarchy check
        headings = [line for line in body.splitlines() if line.startswith("#")]
        if headings and not any(h.startswith("## ") for h in headings):
            warnings.append("No top-level section headings (## ) found in concept body.")

        return len(warnings) == 0, warnings
