"""
ChangeEngine: Applies atomic documentation change events to corpus chunks/files.
Supports event types: add, modify, delete, contradict, version.
Tracks applied changes in a state ledger.
"""

import json
import hashlib
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


@dataclass
class ChangeEvent:
    event_id: str
    event_type: str  # add, modify, delete, contradict, version
    target_doc_id: str  # e.g. k8s-pod-001
    target_chunk_id: Optional[str] = None
    before_text: Optional[str] = None
    after_text: Optional[str] = None
    is_real: bool = True
    description: str = ""
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class ChangeEngine:
    def __init__(self, corpus_chunks_dir: str = "data/corpus_snapshot/chunks"):
        self.chunks_dir = Path(corpus_chunks_dir)
        self.applied_events: List[Dict[str, Any]] = []

    def apply_event(self, event: ChangeEvent, backup_dir: Optional[Path] = None) -> bool:
        """Apply a ChangeEvent to the target chunk file."""
        target_file = self.chunks_dir / f"{event.target_doc_id}.json"
        if not target_file.exists():
            raise FileNotFoundError(f"Target document chunks file not found: {target_file}")

        data = json.loads(target_file.read_text())
        chunks = data if isinstance(data, list) else data.get("chunks", [])

        # Backup if requested
        if backup_dir:
            backup_dir.mkdir(parents=True, exist_ok=True)
            backup_file = backup_dir / f"{event.target_doc_id}.json.orig"
            if not backup_file.exists():
                backup_file.write_text(target_file.read_text())

        applied = False

        if event.event_type == "add":
            # Add a new chunk to the document
            new_idx = len(chunks)
            cid = event.target_chunk_id or f"{event.target_doc_id}_c{new_idx:04d}"
            new_chunk = {
                "chunk_id": cid,
                "text": event.after_text or "",
                "added_by_event": event.event_id,
            }
            chunks.append(new_chunk)
            applied = True

        elif event.event_type in ("modify", "contradict", "version"):
            # Modify existing chunk text
            for ch in chunks:
                if ch.get("chunk_id") == event.target_chunk_id or ch.get("id") == event.target_chunk_id:
                    ch["original_text"] = ch.get("text")
                    ch["text"] = event.after_text
                    ch["modified_by_event"] = event.event_id
                    applied = True
                    break

        elif event.event_type == "delete":
            # Remove chunk from active chunks list
            initial_len = len(chunks)
            chunks = [ch for ch in chunks if ch.get("chunk_id") != event.target_chunk_id and ch.get("id") != event.target_chunk_id]
            if len(chunks) < initial_len:
                applied = True

        if applied:
            if isinstance(data, list):
                target_file.write_text(json.dumps(chunks, indent=2))
            else:
                data["chunks"] = chunks
                target_file.write_text(json.dumps(data, indent=2))
            self.applied_events.append(asdict(event))

        return applied
