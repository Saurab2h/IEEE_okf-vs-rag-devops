"""
Unit tests for Gate G6: Documentation Change Engine and Revert logic.
"""

import json
import tempfile
from pathlib import Path
from src.changes.engine import ChangeEngine, ChangeEvent
from src.changes.revert import ChangeReverter


def test_change_engine_apply_and_revert():
    with tempfile.TemporaryDirectory() as tmpdir:
        chunks_dir = Path(tmpdir) / "chunks"
        chunks_dir.mkdir(parents=True)
        backup_dir = Path(tmpdir) / "backups"

        # Create dummy chunk file
        doc_id = "test-doc-001"
        target_file = chunks_dir / f"{doc_id}.json"
        initial_chunks = [
            {"chunk_id": f"{doc_id}_c0001", "text": "Original text for chunk 1."},
            {"chunk_id": f"{doc_id}_c0002", "text": "Original text for chunk 2."},
        ]
        target_file.write_text(json.dumps(initial_chunks, indent=2))

        engine = ChangeEngine(corpus_chunks_dir=str(chunks_dir))

        # Test modify event
        ev = ChangeEvent(
            event_id="evt-001",
            event_type="modify",
            target_doc_id=doc_id,
            target_chunk_id=f"{doc_id}_c0001",
            before_text="Original text for chunk 1.",
            after_text="Updated text for chunk 1 (changed!).",
            is_real=True,
            description="Doc update event",
        )
        applied = engine.apply_event(ev, backup_dir=backup_dir)
        assert applied

        # Verify modification
        data = json.loads(target_file.read_text())
        assert data[0]["text"] == "Updated text for chunk 1 (changed!)."
        assert data[0]["modified_by_event"] == "evt-001"

        # Revert
        reverter = ChangeReverter(corpus_chunks_dir=str(chunks_dir))
        reverted = reverter.revert_from_backup(backup_dir)
        assert f"{doc_id}.json" in reverted

        # Verify pristine restoration
        reverted_data = json.loads(target_file.read_text())
        assert reverted_data[0]["text"] == "Original text for chunk 1."
        assert "modified_by_event" not in reverted_data[0]
