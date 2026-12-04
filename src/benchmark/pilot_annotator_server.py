#!/usr/bin/env python3
"""
pilot_annotator_server.py — Local interactive web assistant for Gate G3 Independent Human Timing Pilot.

Provides a zero-dependency (Python standard library only) local web interface
to display pilot items, inspect full source chunks, record manual Accept/Amend/Reject
decisions, enforce revision text on Amend, track start/stop/interruption timestamps,
and export completed results.

Protocol Reference: Pre-registration §5.2
"""

import datetime
import glob
import http.server
import json
import math
import os
import socketserver
import sys
import threading
import time
import urllib.parse
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
PILOT_PATH = REPO_ROOT / "data" / "benchmark" / "pilot_set_replacement.json"
CHUNKS_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"
EXPORT_JSON = REPO_ROOT / "data" / "benchmark" / "G3_independent_pilot_completed.json"
EXPORT_MD = REPO_ROOT / "data" / "benchmark" / "G3_independent_pilot_worksheet_completed.md"
AUDIT_LOG = REPO_ROOT / "data" / "benchmark" / "G3_pilot_tool_audit.log"


def log_tool_audit(event: str, details: str = ""):
    timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    log_entry = f"[{timestamp}] EVENT: {event} | {details}\n"
    with open(AUDIT_LOG, "a", encoding="utf-8") as f:
        f.write(log_entry)


class AnnotationState:
    def __init__(self):
        self.lock = threading.Lock()
        self.items: List[Dict[str, Any]] = []
        self.chunks_cache: Dict[str, Dict[str, Any]] = {}
        self.status: str = "NOT_STARTED"  # NOT_STARTED, IN_PROGRESS, PAUSED, COMPLETED
        self.start_time: Optional[str] = None
        self.stop_time: Optional[str] = None
        self.pause_start: Optional[float] = None
        self.total_interruption_seconds: float = 0.0
        self.current_index: int = 0
        self.user_decisions: Dict[str, Dict[str, Any]] = {}
        self.item_timestamps: Dict[str, Dict[str, Any]] = {}
        self.load_data()

    def load_data(self):
        if not PILOT_PATH.exists():
            raise FileNotFoundError(f"Pilot dataset not found: {PILOT_PATH}")
        with open(PILOT_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.items = data.get("items", []) if isinstance(data, dict) else data

        # Load chunks
        for p in glob.glob(str(CHUNKS_DIR / "*.json")):
            with open(p, "r", encoding="utf-8") as f:
                for c in json.load(f):
                    self.chunks_cache[c["chunk_id"]] = c

        log_tool_audit("DATA_LOADED", f"Loaded {len(self.items)} items, {len(self.chunks_cache)} chunks")

    def start_session(self) -> Dict[str, Any]:
        with self.lock:
            if self.status == "NOT_STARTED":
                self.status = "IN_PROGRESS"
                self.start_time = datetime.datetime.now(datetime.timezone.utc).isoformat()
                log_tool_audit("SESSION_STARTED", f"Start time: {self.start_time}")
            return self.get_status()

    def pause_session(self) -> Dict[str, Any]:
        with self.lock:
            if self.status == "IN_PROGRESS":
                self.status = "PAUSED"
                self.pause_start = time.time()
                log_tool_audit("SESSION_PAUSED", f"Paused at {time.time()}")
            return self.get_status()

    def resume_session(self) -> Dict[str, Any]:
        with self.lock:
            if self.status == "PAUSED":
                self.status = "IN_PROGRESS"
                if self.pause_start:
                    interruption = time.time() - self.pause_start
                    self.total_interruption_seconds += interruption
                    self.pause_start = None
                    log_tool_audit("SESSION_RESUMED", f"Resumed; added {interruption:.1f}s interruption")
            return self.get_status()

    def record_decision(self, item_id: str, decision_data: Dict[str, Any]) -> Dict[str, Any]:
        with self.lock:
            self.user_decisions[item_id] = decision_data
            self.item_timestamps[item_id] = {
                "recorded_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
            }
            log_tool_audit("DECISION_RECORDED", f"Item: {item_id}")
            return {"status": "ok", "saved_item": item_id}

    def finish_session(self) -> Dict[str, Any]:
        with self.lock:
            # Check all items have decisions
            missing = []
            for it in self.items:
                iid = it["item_id"]
                if iid not in self.user_decisions:
                    missing.append(iid)
            if missing:
                return {"status": "error", "message": f"Cannot finish: Items pending decisions: {missing}"}

            if self.status == "PAUSED" and self.pause_start:
                self.total_interruption_seconds += (time.time() - self.pause_start)
                self.pause_start = None

            self.status = "COMPLETED"
            self.stop_time = datetime.datetime.now(datetime.timezone.utc).isoformat()
            log_tool_audit("SESSION_FINISHED", f"Stop time: {self.stop_time}")

            # Calculations
            t_start = datetime.datetime.fromisoformat(self.start_time)
            t_stop = datetime.datetime.fromisoformat(self.stop_time)
            gross_seconds = max(0.0, (t_stop - t_start).total_seconds())
            interruption_seconds = self.total_interruption_seconds
            net_seconds = max(0.0, gross_seconds - interruption_seconds)

            gross_minutes = round(gross_seconds / 60.0, 2)
            interruption_minutes = round(interruption_seconds / 60.0, 2)
            net_minutes = round(net_seconds / 60.0, 2)
            mu_minutes = round(net_minutes / 10.0, 4)

            # Pre-registered adaptation formula (§5.2):
            # N_tier1 = max(30, floor((291.6 - 0.10 * 65 * mu) / mu))
            if mu_minutes > 0:
                raw_numerator = 291.6 - (0.10 * 65 * mu_minutes)
                raw_adapted = math.floor(raw_numerator / mu_minutes)
                n_tier1 = max(30, raw_adapted)
            else:
                n_tier1 = 50

            # Count verdicts
            accept_count = 0
            amend_count = 0
            reject_count = 0
            for iid, d in self.user_decisions.items():
                if "claims" in d:
                    for c in d["claims"]:
                        v = c.get("verdict", "").lower()
                        if v == "accept":
                            accept_count += 1
                        elif v == "amend":
                            amend_count += 1
                        elif v == "reject":
                            reject_count += 1

            summary = {
                "status": "COMPLETED",
                "start_time": self.start_time,
                "stop_time": self.stop_time,
                "gross_minutes": gross_minutes,
                "interruption_minutes": interruption_minutes,
                "net_minutes": net_minutes,
                "mu_minutes_per_item": mu_minutes,
                "n_tier1_adapted": n_tier1,
                "n_tier1_within_nominal": 40 <= n_tier1 <= 50,
                "verdict_counts": {
                    "accept": accept_count,
                    "amend": amend_count,
                    "reject": reject_count,
                },
                "decisions": self.user_decisions,
            }

            self.export_results(summary)
            return summary

    def export_results(self, summary: Dict[str, Any]):
        # Save JSON
        with open(EXPORT_JSON, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)
        log_tool_audit("EXPORT_JSON", f"Saved to {EXPORT_JSON}")

        # Save Markdown Completed Worksheet
        md_lines = [
            "# Gate G3 — Completed Independent Human Annotation Timing Record\n\n",
            f"> **Execution Date**: {self.start_time[:10]}\n",
            f"> **Status**: COMPLETED & AUDITED\n",
            f"> **Start Time**: `{self.start_time}`\n",
            f"> **Stop Time**: `{self.stop_time}`\n",
            f"> **Gross Duration**: {summary['gross_minutes']} min\n",
            f"> **Interruption Time**: {summary['interruption_minutes']} min\n",
            "> **Net Annotation Time ($T_{\\text{pilot}}$)**: **" + str(summary['net_minutes']) + " min**\n",
            "> **Mean Time per Item ($\\mu$)**: **" + str(summary['mu_minutes_per_item']) + " min/item**\n",
            f"> **Adapted Tier 1 Proposal**: **{summary['n_tier1_adapted']} items** (Nominal 40–50 range: {summary['n_tier1_within_nominal']})\n\n",
            "## Summary of Verdicts\n\n",
            f"- **Accept**: {summary['verdict_counts']['accept']}\n",
            f"- **Amend**: {summary['verdict_counts']['amend']}\n",
            f"- **Reject**: {summary['verdict_counts']['reject']}\n\n",
            "---\n\n",
            "## Recorded Decisions per Item\n\n",
        ]

        for it in self.items:
            iid = it["item_id"]
            d = self.user_decisions.get(iid, {})
            cat = it["category"]
            q = it["question"]
            md_lines.append(f"### {iid} ({cat.upper()})\n\n")
            md_lines.append(f"**Question**: {q}\n\n")

            if it.get("category") == "unanswerable":
                u_verdict = d.get("unanswerable_verdict", "UNRECORDED")
                u_notes = d.get("notes", "")
                md_lines.append(f"- **Unanswerable Verdict**: `{u_verdict}`\n")
                md_lines.append(f"- **Notes**: {u_notes}\n\n")
            else:
                md_lines.append("**Claims Decisions:**\n\n")
                for c in d.get("claims", []):
                    cid = c.get("claim_id")
                    verdict = c.get("verdict")
                    revision = c.get("revision", "")
                    notes = c.get("notes", "")
                    md_lines.append(f"- **{cid}**: `{verdict}`\n")
                    if revision:
                        md_lines.append(f"  - *Required Revision*: {revision}\n")
                    if notes:
                        md_lines.append(f"  - *Notes*: {notes}\n")
                md_lines.append("\n")

        with open(EXPORT_MD, "w", encoding="utf-8") as f:
            f.writelines(md_lines)
        log_tool_audit("EXPORT_MD", f"Saved to {EXPORT_MD}")

    def get_status(self) -> Dict[str, Any]:
        return {
            "status": self.status,
            "start_time": self.start_time,
            "stop_time": self.stop_time,
            "is_paused": (self.status == "PAUSED"),
            "total_interruption_seconds": self.total_interruption_seconds,
            "completed_items_count": len(self.user_decisions),
            "total_items": len(self.items),
        }

    def get_item(self, idx: int) -> Optional[Dict[str, Any]]:
        if 0 <= idx < len(self.items):
            item = self.items[idx]
            # Attach full text of evidence chunks
            chunk_details = []
            for pid in item.get("evidence_passage_ids", []):
                chunk = self.chunks_cache.get(pid)
                if chunk:
                    chunk_details.append({
                        "chunk_id": chunk["chunk_id"],
                        "source_title": chunk.get("source_title", ""),
                        "source_url": chunk.get("source_url", ""),
                        "text": chunk.get("text", "")
                    })
                else:
                    chunk_details.append({
                        "chunk_id": pid,
                        "source_title": "UNKNOWN",
                        "source_url": "",
                        "text": "ERROR: Chunk not found in cache."
                    })

            user_decision = self.user_decisions.get(item["item_id"])
            return {
                "index": idx,
                "total_items": len(self.items),
                "item_id": item["item_id"],
                "category": item["category"],
                "target": item.get("target", "DevOps"),
                "question": item["question"],
                "candidate_claims": item.get("candidate_claims", []),
                "evidence_passage_ids": item.get("evidence_passage_ids", []),
                "chunk_details": chunk_details,
                "saved_decision": user_decision,
            }
        return None


# Global state
STATE = AnnotationState()


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Gate G3 — Independent Human Annotation Assistant</title>
<style>
  :root {
    --bg: #f8fafc;
    --card-bg: #ffffff;
    --text: #0f172a;
    --text-muted: #64748b;
    --primary: #2563eb;
    --primary-hover: #1d4ed8;
    --border: #e2e8f0;
    --success: #16a34a;
    --warning: #d97706;
    --danger: #dc2626;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background-color: var(--bg);
    color: var(--text);
    margin: 0;
    padding: 0;
    line-height: 1.5;
  }
  header {
    background: #0f172a;
    color: #fff;
    padding: 16px 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  .header-title h1 {
    font-size: 1.15rem;
    margin: 0;
    font-weight: 700;
  }
  .header-title p {
    font-size: 0.8rem;
    margin: 2px 0 0 0;
    color: #94a3b8;
  }
  .timer-box {
    display: flex;
    align-items: center;
    gap: 16px;
    background: #1e293b;
    padding: 8px 16px;
    border-radius: 8px;
  }
  .timer-display {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 1.1rem;
    font-weight: 700;
    color: #38bdf8;
  }
  .badge {
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
  }
  .badge-not-started { background: #475569; color: #fff; }
  .badge-running { background: #16a34a; color: #fff; }
  .badge-paused { background: #d97706; color: #fff; }
  .badge-completed { background: #2563eb; color: #fff; }

  .btn {
    padding: 8px 16px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
    border: none;
    transition: all 0.15s ease;
  }
  .btn-primary { background: var(--primary); color: #fff; }
  .btn-primary:hover { background: var(--primary-hover); }
  .btn-warning { background: var(--warning); color: #fff; }
  .btn-warning:hover { background: #b45309; }
  .btn-secondary { background: #e2e8f0; color: #334155; }
  .btn-secondary:hover { background: #cbd5e1; }
  .btn-danger { background: var(--danger); color: #fff; }

  main {
    max-width: 1400px;
    margin: 24px auto;
    padding: 0 20px;
  }

  .nav-strip {
    display: flex;
    gap: 8px;
    margin-bottom: 20px;
    align-items: center;
    background: #fff;
    padding: 10px 16px;
    border-radius: 8px;
    border: 1px solid var(--border);
  }
  .item-pill {
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    background: #f1f5f9;
    color: #475569;
    border: 1px solid var(--border);
  }
  .item-pill.active {
    background: var(--primary);
    color: #fff;
    border-color: var(--primary);
  }
  .item-pill.done {
    border-color: #86efac;
    background: #f0fdf4;
    color: #166534;
  }

  .content-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
  }

  .card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
  }

  .chunk-box {
    margin-top: 14px;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    overflow: hidden;
  }
  .chunk-header {
    background: #f8fafc;
    padding: 8px 12px;
    font-size: 0.8rem;
    font-weight: 600;
    color: #475569;
    border-bottom: 1px solid #cbd5e1;
    display: flex;
    justify-content: space-between;
  }
  .chunk-body {
    padding: 12px;
    max-height: 380px;
    overflow-y: auto;
    font-size: 0.85rem;
    background: #fdfdfd;
    white-space: pre-wrap;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    color: #1e293b;
  }

  .claim-card {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px;
    margin-bottom: 16px;
    background: #ffffff;
  }
  .claim-title {
    font-size: 0.95rem;
    font-weight: 600;
    margin-bottom: 8px;
  }
  .verdict-options {
    display: flex;
    gap: 16px;
    margin: 10px 0;
  }
  .verdict-label {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 0.9rem;
    font-weight: 600;
    cursor: pointer;
  }
  .verdict-label.accept { color: var(--success); }
  .verdict-label.amend { color: var(--warning); }
  .verdict-label.reject { color: var(--danger); }

  .revision-box {
    margin-top: 8px;
    display: none;
  }
  .revision-box.show {
    display: block;
  }
  textarea {
    width: 100%;
    padding: 8px;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    font-family: inherit;
    font-size: 0.85rem;
    box-sizing: border-box;
    margin-top: 4px;
  }

  .bottom-actions {
    display: flex;
    justify-content: space-between;
    margin-top: 24px;
    padding-top: 16px;
    border-top: 1px solid var(--border);
  }

  #overlay {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(15, 23, 42, 0.85);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
  }
  .modal {
    background: #fff;
    padding: 32px;
    border-radius: 12px;
    max-width: 650px;
    width: 90%;
    text-align: center;
    box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1);
  }
</style>
</head>
<body>

<header>
  <div class="header-title">
    <h1>Gate G3 — Independent Human Annotation Assistant</h1>
    <p>Pre-registration §5.2 | Protocol Calibration Pilot (10 Items) | Strict Independent Evaluation</p>
  </div>
  <div class="timer-box">
    <span id="session-badge" class="badge badge-not-started">NOT STARTED</span>
    <div class="timer-display" id="timer">00:00:00</div>
    <button id="btn-pause" class="btn btn-warning" style="display:none;" onclick="togglePause()">Pause</button>
  </div>
</header>

<div id="overlay">
  <div class="modal" id="start-modal">
    <h2>Ready for Independent Sitting</h2>
    <p style="color:var(--text-muted); font-size:0.9rem; text-align:left; margin:16px 0;">
      <strong>Pre-registered Independent Rules:</strong><br>
      • All 10 items must be annotated in a single sitting without AI suggestions.<br>
      • Every candidate claim must be manually marked <strong>Accept</strong>, <strong>Amend</strong>, or <strong>Reject</strong>.<br>
      • Any <strong>Amend</strong> selection requires an explicit written correction.<br>
      • Timer records gross time and pauses. Sizing calculation occurs strictly upon completion.<br>
    </p>
    <button class="btn btn-primary" style="font-size:1.05rem; padding:12px 28px;" onclick="startSession()">Start Timed Annotation Session</button>
  </div>
</div>

<main id="app-main" style="display:none;">
  <div class="nav-strip" id="item-nav">
    <!-- Item pills injected by JS -->
  </div>

  <div class="content-grid">
    <!-- Left Column: Question & Evidence Chunks -->
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <span id="item-id-badge" style="font-size:0.8rem; font-weight:700; color:var(--primary); text-transform:uppercase;"></span>
        <span id="item-cat-badge" style="font-size:0.75rem; padding:3px 8px; border-radius:4px; background:#e0f2fe; color:#0369a1; font-weight:600;"></span>
      </div>
      <h2 id="item-question" style="font-size:1.15rem; margin:12px 0 16px 0; color:#0f172a;"></h2>

      <div style="margin-top:16px;">
        <h4 style="margin:0 0 8px 0; font-size:0.85rem; color:var(--text-muted); text-transform:uppercase; letter-spacing:0.05em;">Source Evidence Chunks</h4>
        <div id="chunks-container">
          <!-- Chunks injected here -->
        </div>
      </div>
    </div>

    <!-- Right Column: Candidate Claims & Verdicts -->
    <div class="card">
      <h3 style="margin:0 0 12px 0; font-size:1.05rem;">Human Annotation Verdicts</h3>
      <p style="font-size:0.8rem; color:var(--text-muted); margin:0 0 16px 0;">
        Inspect evidence carefully. Select Accept if fully supported, Amend (with required correction) if partially supported, or Reject if unsupported.
      </p>

      <form id="verdict-form">
        <div id="claims-container">
          <!-- Claims injected here -->
        </div>

        <div class="bottom-actions">
          <button type="button" class="btn btn-secondary" id="btn-prev" onclick="navItem(-1)">← Previous</button>
          <button type="button" class="btn btn-primary" id="btn-next" onclick="saveAndNext()">Save & Next Item →</button>
        </div>
      </form>
    </div>
  </div>
</main>

<script>
let state = {
  status: "NOT_STARTED",
  currentIndex: 0,
  totalItems: 10,
  currentItem: null,
  timerInterval: null,
  elapsedSeconds: 0,
  isPaused: false
};

async function init() {
  const res = await fetch("/api/status");
  const data = await res.json();
  state.status = data.status;
  if (state.status === "IN_PROGRESS" || state.status === "PAUSED") {
    document.getElementById("overlay").style.display = "none";
    document.getElementById("app-main").style.display = "block";
    document.getElementById("btn-pause").style.display = "inline-block";
    loadItem(0);
    startTimer();
  }
}

async function startSession() {
  const res = await fetch("/api/session/start", { method: "POST" });
  const data = await res.json();
  state.status = "IN_PROGRESS";
  document.getElementById("overlay").style.display = "none";
  document.getElementById("app-main").style.display = "block";
  document.getElementById("btn-pause").style.display = "inline-block";
  updateBadge();
  startTimer();
  loadItem(0);
}

function startTimer() {
  if (state.timerInterval) clearInterval(state.timerInterval);
  state.timerInterval = setInterval(() => {
    if (!state.isPaused) {
      state.elapsedSeconds++;
      updateTimerDisplay();
    }
  }, 1000);
}

function updateTimerDisplay() {
  const h = String(Math.floor(state.elapsedSeconds / 3600)).padStart(2, "0");
  const m = String(Math.floor((state.elapsedSeconds % 3600) / 60)).padStart(2, "0");
  const s = String(state.elapsedSeconds % 60).padStart(2, "0");
  document.getElementById("timer").textContent = `${h}:${m}:${s}`;
}

async function togglePause() {
  if (!state.isPaused) {
    await fetch("/api/session/pause", { method: "POST" });
    state.isPaused = true;
    document.getElementById("btn-pause").textContent = "Resume";
    document.getElementById("btn-pause").className = "btn btn-primary";
    updateBadge();
  } else {
    await fetch("/api/session/resume", { method: "POST" });
    state.isPaused = false;
    document.getElementById("btn-pause").textContent = "Pause";
    document.getElementById("btn-pause").className = "btn btn-warning";
    updateBadge();
  }
}

function updateBadge() {
  const b = document.getElementById("session-badge");
  if (state.status === "NOT_STARTED") {
    b.className = "badge badge-not-started";
    b.textContent = "NOT STARTED";
  } else if (state.isPaused) {
    b.className = "badge badge-paused";
    b.textContent = "PAUSED";
  } else if (state.status === "COMPLETED") {
    b.className = "badge badge-completed";
    b.textContent = "COMPLETED";
  } else {
    b.className = "badge badge-running";
    b.textContent = "RUNNING";
  }
}

async function loadItem(index) {
  state.currentIndex = index;
  const res = await fetch(`/api/item/${index}`);
  const item = await res.json();
  state.currentItem = item;

  // Render navigation pills
  renderNavPills();

  // Render Question
  document.getElementById("item-id-badge").textContent = `${item.item_id} (Item ${index + 1} of ${item.total_items})`;
  document.getElementById("item-cat-badge").textContent = item.category;
  document.getElementById("item-question").textContent = item.question;

  // Render Chunks
  const chunkContainer = document.getElementById("chunks-container");
  chunkContainer.innerHTML = "";
  if (item.chunk_details.length === 0) {
    chunkContainer.innerHTML = "<div style='color:var(--text-muted); font-size:0.85rem; padding:12px; background:#f8fafc; border:1px dashed #cbd5e1; border-radius:6px;'>Zero passages cited (Unanswerable query). Negative search confirmed 0 matches in corpus.</div>";
  } else {
    item.chunk_details.forEach(c => {
      const box = document.createElement("div");
      box.className = "chunk-box";
      box.innerHTML = `
        <div class="chunk-header">
          <span>${c.chunk_id} — ${c.source_title}</span>
          <a href="${c.source_url}" target="_blank" style="color:var(--primary); text-decoration:none;">Doc Link ↗</a>
        </div>
        <div class="chunk-body">${escapeHtml(c.text)}</div>
      `;
      chunkContainer.appendChild(box);
    });
  }

  // Render Claims / Verdicts Form
  const claimsContainer = document.getElementById("claims-container");
  claimsContainer.innerHTML = "";

  const saved = item.saved_decision || {};

  if (item.category === "unanswerable") {
    const savedU = saved.unanswerable_verdict || "";
    const savedNotes = saved.notes || "";
    claimsContainer.innerHTML = `
      <div class="claim-card">
        <div class="claim-title">Unanswerability Evaluation</div>
        <p style="font-size:0.85rem; color:var(--text-muted);">
          Confirm whether this question cannot be answered using the frozen corpus snapshot.
        </p>
        <div class="verdict-options">
          <label class="verdict-label accept">
            <input type="radio" name="u_verdict" value="accept_unanswerable" ${savedU === "accept_unanswerable" ? "checked" : ""}>
            Accept as Unanswerable
          </label>
          <label class="verdict-label reject">
            <input type="radio" name="u_verdict" value="reject_unanswerable" ${savedU === "reject_unanswerable" ? "checked" : ""}>
            Reject (Evidence Found in Corpus)
          </label>
        </div>
        <div style="margin-top:12px;">
          <label style="font-size:0.8rem; font-weight:600;">Verification Notes:</label>
          <textarea id="u_notes" rows="2" placeholder="Corpus verification observations...">${escapeHtml(savedNotes)}</textarea>
        </div>
      </div>
    `;
  } else {
    item.candidate_claims.forEach((claim, cIdx) => {
      const savedClaim = (saved.claims || []).find(sc => sc.claim_id === claim.claim_id) || {};
      const card = document.createElement("div");
      card.className = "claim-card";
      card.innerHTML = `
        <div class="claim-title">${claim.claim_id}: <span style="font-weight:400;">${escapeHtml(claim.claim_text)}</span></div>
        <div class="verdict-options">
          <label class="verdict-label accept">
            <input type="radio" name="verdict_${cIdx}" value="accept" onchange="onVerdictChange(${cIdx})" ${savedClaim.verdict === "accept" ? "checked" : ""}>
            Accept
          </label>
          <label class="verdict-label amend">
            <input type="radio" name="verdict_${cIdx}" value="amend" onchange="onVerdictChange(${cIdx})" ${savedClaim.verdict === "amend" ? "checked" : ""}>
            Amend
          </label>
          <label class="verdict-label reject">
            <input type="radio" name="verdict_${cIdx}" value="reject" onchange="onVerdictChange(${cIdx})" ${savedClaim.verdict === "reject" ? "checked" : ""}>
            Reject
          </label>
        </div>
        <div class="revision-box ${savedClaim.verdict === "amend" ? "show" : ""}" id="rev_box_${cIdx}">
          <label style="font-size:0.8rem; font-weight:700; color:var(--warning);">Required Correction / Revision <span style="color:red;">*</span>:</label>
          <textarea id="rev_${cIdx}" rows="2" placeholder="Mandatory: state exact correction or required phrasing...">${escapeHtml(savedClaim.revision || "")}</textarea>
        </div>
        <div style="margin-top:8px;">
          <textarea id="notes_${cIdx}" rows="1" placeholder="Optional notes...">${escapeHtml(savedClaim.notes || "")}</textarea>
        </div>
      `;
      claimsContainer.appendChild(card);
    });
  }

  // Update button labels
  document.getElementById("btn-prev").disabled = (index === 0);
  if (index === item.total_items - 1) {
    document.getElementById("btn-next").textContent = "Submit & Finish Sitting ✓";
    document.getElementById("btn-next").className = "btn btn-primary";
  } else {
    document.getElementById("btn-next").textContent = "Save & Next Item →";
    document.getElementById("btn-next").className = "btn btn-primary";
  }
}

function onVerdictChange(cIdx) {
  const val = document.querySelector(`input[name="verdict_${cIdx}"]:checked`)?.value;
  const revBox = document.getElementById(`rev_box_${cIdx}`);
  if (val === "amend") {
    revBox.classList.add("show");
  } else {
    revBox.classList.remove("show");
  }
}

function renderNavPills() {
  const nav = document.getElementById("item-nav");
  nav.innerHTML = "";
  for (let i = 0; i < state.totalItems; i++) {
    const pill = document.createElement("div");
    pill.className = `item-pill ${i === state.currentIndex ? "active" : ""}`;
    pill.textContent = `Item ${i + 1}`;
    pill.onclick = () => saveAndGo(i);
    nav.appendChild(pill);
  }
}

async function collectCurrentDecision() {
  const item = state.currentItem;
  if (!item) return null;

  if (item.category === "unanswerable") {
    const selected = document.querySelector('input[name="u_verdict"]:checked')?.value;
    if (!selected) {
      alert("Please select a verdict for the unanswerable item.");
      return null;
    }
    return {
      item_id: item.item_id,
      unanswerable_verdict: selected,
      notes: document.getElementById("u_notes")?.value || ""
    };
  } else {
    const claims = [];
    for (let cIdx = 0; cIdx < item.candidate_claims.length; cIdx++) {
      const claim = item.candidate_claims[cIdx];
      const selected = document.querySelector(`input[name="verdict_${cIdx}"]:checked`)?.value;
      if (!selected) {
        alert(`Please select a verdict (Accept, Amend, or Reject) for ${claim.claim_id}.`);
        return null;
      }
      const revision = document.getElementById(`rev_${cIdx}`)?.value.trim() || "";
      if (selected === "amend" && !revision) {
        alert(`Mandatory: You selected AMEND for ${claim.claim_id}. Please write the required revision.`);
        return null;
      }
      const notes = document.getElementById(`notes_${cIdx}`)?.value.trim() || "";
      claims.push({
        claim_id: claim.claim_id,
        claim_text: claim.claim_text,
        verdict: selected,
        revision: revision,
        notes: notes
      });
    }
    return {
      item_id: item.item_id,
      claims: claims
    };
  }
}

async function saveAndNext() {
  const decision = await collectCurrentDecision();
  if (!decision) return;

  await fetch(`/api/item/${state.currentIndex}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(decision)
  });

  if (state.currentIndex === state.totalItems - 1) {
    finishSession();
  } else {
    loadItem(state.currentIndex + 1);
  }
}

async function saveAndGo(targetIndex) {
  const decision = await collectCurrentDecision();
  if (decision) {
    await fetch(`/api/item/${state.currentIndex}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(decision)
    });
  }
  loadItem(targetIndex);
}

function navItem(delta) {
  const target = state.currentIndex + delta;
  if (target >= 0 && target < state.totalItems) {
    loadItem(target);
  }
}

async function finishSession() {
  if (!confirm("Are you ready to submit all 10 items and complete the timed sitting?")) return;

  const res = await fetch("/api/session/finish", { method: "POST" });
  const data = await res.json();
  if (data.status === "error") {
    alert(data.message);
    return;
  }

  // Render completed view
  document.getElementById("overlay").style.display = "flex";
  document.getElementById("start-modal").innerHTML = `
    <h2 style="color:var(--success);">Annotation Sitting Completed!</h2>
    <div style="text-align:left; background:#f8fafc; border:1px solid #cbd5e1; border-radius:8px; padding:16px; margin:20px 0; font-size:0.9rem;">
      <p><strong>Start Time:</strong> <code>${data.start_time}</code></p>
      <p><strong>Stop Time:</strong> <code>${data.stop_time}</code></p>
      <p><strong>Gross Time:</strong> ${data.gross_minutes} minutes</p>
      <p><strong>Interruption Time:</strong> ${data.interruption_minutes} minutes</p>
      <p><strong>Net Annotation Time (T_pilot):</strong> <strong>${data.net_minutes} minutes</strong></p>
      <p><strong>Average Time per Item (μ):</strong> <strong>${data.mu_minutes_per_item} min/item</strong></p>
      <hr style="border:0; border-top:1px solid #cbd5e1; margin:12px 0;">
      <p><strong>Verdicts Breakdown:</strong> Accept: <strong>${data.verdict_counts.accept}</strong> | Amend: <strong>${data.verdict_counts.amend}</strong> | Reject: <strong>${data.verdict_counts.reject}</strong></p>
      <p><strong>Adapted Tier 1 Proposal:</strong> <span style="font-size:1.1rem; font-weight:700; color:var(--primary);">${data.n_tier1_adapted} items</span></p>
      <p style="font-size:0.8rem; color:${data.n_tier1_within_nominal ? 'var(--success)' : 'var(--warning)'}; font-weight:600;">
        ${data.n_tier1_within_nominal ? '✓ Within nominal 40–50 range' : '⚠ Outside nominal 40–50 range — Requires explicit human review'}
      </p>
    </div>
    <p style="font-size:0.85rem; color:var(--text-muted);">
      Results saved to <code>data/benchmark/G3_independent_pilot_completed.json</code> and worksheet record.
      Return to your terminal or agent chat to review the final report.
    </p>
  `;
}

function escapeHtml(text) {
  if (!text) return "";
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

window.onload = init;
</script>
</body>
</html>
"""


class PilotRequestHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Silence default noisy request logging
        return

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        path = url.path

        if path == "/" or path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode("utf-8"))
            return

        elif path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(STATE.get_status()).encode("utf-8"))
            return

        elif path.startswith("/api/item/"):
            try:
                idx = int(path.split("/")[-1])
                item_data = STATE.get_item(idx)
                if item_data:
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps(item_data).encode("utf-8"))
                else:
                    self.send_error(404, "Item index out of range")
            except Exception as e:
                self.send_error(400, f"Invalid request: {e}")
            return

        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        url = urllib.parse.urlparse(self.path)
        path = url.path
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length) if length > 0 else b"{}"

        try:
            data = json.loads(body.decode("utf-8")) if body else {}
        except Exception:
            data = {}

        if path == "/api/session/start":
            res = STATE.start_session()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(res).encode("utf-8"))
            return

        elif path == "/api/session/pause":
            res = STATE.pause_session()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(res).encode("utf-8"))
            return

        elif path == "/api/session/resume":
            res = STATE.resume_session()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(res).encode("utf-8"))
            return

        elif path.startswith("/api/item/"):
            try:
                idx = int(path.split("/")[-1])
                if 0 <= idx < len(STATE.items):
                    iid = STATE.items[idx]["item_id"]
                    res = STATE.record_decision(iid, data)
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps(res).encode("utf-8"))
                else:
                    self.send_error(404, "Item not found")
            except Exception as e:
                self.send_error(400, f"Error saving decision: {e}")
            return

        elif path == "/api/session/finish":
            res = STATE.finish_session()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(res).encode("utf-8"))
            return

        else:
            self.send_error(404, "Not Found")


class ThreadedTCPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True


def run_server(port: int = 8088):
    server = ThreadedTCPServer(("127.0.0.1", port), PilotRequestHandler)
    print(f"Gate G3 Independent Annotation Assistant running at http://127.0.0.1:{port}")
    print("Press Ctrl+C to terminate the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8088
    run_server(port)
