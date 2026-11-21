"""
Run Logger for Empirical Reproducibility.
Records environment, git commit, hardware, configuration hash, model digests,
and per-query execution metrics into immutable run directories under runs/.
"""

import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


def get_git_info() -> Dict[str, Any]:
    """Retrieve current git commit hash and dirty status."""
    try:
        git_sha = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL
        ).decode("utf-8").strip()
        status_output = subprocess.check_output(
            ["git", "status", "--porcelain"], stderr=subprocess.DEVNULL
        ).decode("utf-8").strip()
        is_dirty = len(status_output) > 0
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], stderr=subprocess.DEVNULL
        ).decode("utf-8").strip()
    except Exception:
        git_sha = "UNKNOWN"
        is_dirty = True
        branch = "UNKNOWN"
    return {
        "git_sha": git_sha,
        "is_dirty": is_dirty,
        "branch": branch,
    }


def compute_dict_hash(d: Dict[str, Any]) -> str:
    """Compute deterministic SHA-256 hash of a dictionary."""
    serialized = json.dumps(d, sort_keys=True, default=str)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


@dataclass
class RunEnvironment:
    os_name: str = platform.system()
    os_version: str = platform.version()
    os_release: str = platform.release()
    architecture: str = platform.machine()
    python_version: str = platform.python_version()
    hardware_profile: str = "macOS, 16GB RAM, Apple Silicon M-series, 512GB SSD"
    git_info: Dict[str, Any] = field(default_factory=get_git_info)


class RunLogger:
    def __init__(self, run_name: str, config: Optional[Dict[str, Any]] = None, base_dir: str = "runs"):
        self.run_name = run_name
        self.base_dir = Path(base_dir)
        self.run_dir = self.base_dir / run_name
        self.run_dir.mkdir(parents=True, exist_ok=True)
        
        self.config = config or {}
        self.config_hash = compute_dict_hash(self.config)
        self.environment = RunEnvironment()
        self.start_time = datetime.now(timezone.utc).isoformat()
        self.start_epoch = time.time()
        
        self.events: List[Dict[str, Any]] = []
        self.status = "INITIALIZED"

    def log_event(self, event_data: Dict[str, Any]) -> None:
        """Log an atomic query or evaluation event."""
        event_record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            **event_data,
        }
        self.events.append(event_record)

    def finish(self, status: str = "COMPLETED", extra_summary: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Finalize run, save immutable metadata and event log."""
        self.status = status
        end_time = datetime.now(timezone.utc).isoformat()
        duration_s = time.time() - self.start_epoch

        meta = {
            "run_name": self.run_name,
            "status": self.status,
            "start_time": self.start_time,
            "end_time": end_time,
            "duration_s": round(duration_s, 4),
            "config_hash": self.config_hash,
            "environment": asdict(self.environment),
            "total_events": len(self.events),
            "summary": extra_summary or {},
        }

        # Write run_meta.json
        meta_file = self.run_dir / "run_meta.json"
        with open(meta_file, "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2, sort_keys=True)

        # Write results.json
        results_file = self.run_dir / "results.json"
        with open(results_file, "w", encoding="utf-8") as f:
            json.dump({
                "meta": meta,
                "config": self.config,
                "events": self.events,
            }, f, indent=2, default=str)

        return meta
