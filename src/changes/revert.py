"""
ChangeReverter: Restores modified corpus documentation chunks from backup files
or git status to guarantee zero state contamination across test runs.
"""

import shutil
from pathlib import Path
from typing import List


class ChangeReverter:
    def __init__(self, corpus_chunks_dir: str = "data/corpus_snapshot/chunks"):
        self.chunks_dir = Path(corpus_chunks_dir)

    def revert_from_backup(self, backup_dir: Path) -> List[str]:
        """Restore all original files from backup directory."""
        reverted = []
        if not backup_dir.exists():
            return reverted

        for bfile in backup_dir.glob("*.json.orig"):
            target_name = bfile.name[:-5]  # strip .orig
            target_file = self.chunks_dir / target_name
            shutil.copy2(bfile, target_file)
            reverted.append(target_name)

        return reverted

    def cleanup_backup(self, backup_dir: Path) -> None:
        """Remove temporary backup directory after verification."""
        if backup_dir.exists():
            shutil.rmtree(backup_dir)
