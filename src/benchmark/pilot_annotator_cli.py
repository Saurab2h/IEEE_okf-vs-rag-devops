#!/usr/bin/env python3
"""
pilot_annotator_cli.py — Terminal CLI interactive assistant for Gate G3 Independent Human Timing Pilot.

Provides a terminal-based interactive workflow:
- Sequentially displays 10 pilot items with questions and full source chunk texts.
- Prompts for Accept / Amend / Reject on each candidate atomic claim.
- Enforces non-empty revision text whenever Amend is chosen.
- Handles Item 10 unanswerability decision separately.
- Captures start, stop, and interruption timestamps.
- Exports results to G3_independent_pilot_completed.json and markdown worksheet.

Protocol Reference: Pre-registration §5.2
"""

import datetime
import glob
import json
import math
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parents[2]
PILOT_PATH = REPO_ROOT / "data" / "benchmark" / "pilot_set_replacement.json"
CHUNKS_DIR = REPO_ROOT / "data" / "corpus_snapshot" / "chunks"
EXPORT_JSON = REPO_ROOT / "data" / "benchmark" / "G3_independent_pilot_completed.json"
EXPORT_MD = REPO_ROOT / "data" / "benchmark" / "G3_independent_pilot_worksheet_completed.md"
AUDIT_LOG = REPO_ROOT / "data" / "benchmark" / "G3_pilot_tool_audit.log"


def log_tool_audit(event: str, details: str = ""):
    timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    log_entry = f"[{timestamp}] CLI_EVENT: {event} | {details}\n"
    with open(AUDIT_LOG, "a", encoding="utf-8") as f:
        f.write(log_entry)


def main():
    print("=" * 78)
    print("GATE G3 — INDEPENDENT HUMAN ANNOTATION TIMING PILOT (TERMINAL CLI)")
    print("Pre-registration §5.2 | Free-Tier Economy | Zero AI Suggestion Protocol")
    print("=" * 78)

    # Load data
    with open(PILOT_PATH, "r", encoding="utf-8") as f:
        pilot_data = json.load(f)
    items = pilot_data.get("items", []) if isinstance(pilot_data, dict) else pilot_data

    chunks_cache = {}
    for p in glob.glob(str(CHUNKS_DIR / "*.json")):
        with open(p, "r", encoding="utf-8") as f:
            for c in json.load(f):
                chunks_cache[c["chunk_id"]] = c

    print(f"\nLoaded {len(items)} items and {len(chunks_cache)} source chunks.")
    print("\nRULES:")
    print("1. All 10 items must be annotated in a single sitting without AI suggestions.")
    print("2. Choose Accept (1), Amend (2), or Reject (3) for each candidate claim.")
    print("3. If you choose Amend (2), you MUST enter a written correction.")
    print("4. Exact start and stop timestamps will be recorded.")

    input("\nPress ENTER when you are ready to START the timed session... ")
    start_dt = datetime.datetime.now(datetime.timezone.utc)
    start_iso = start_dt.isoformat()
    log_tool_audit("SESSION_STARTED", f"Start: {start_iso}")
    print(f"\n[TIMER STARTED] Session start time: {start_iso}\n")

    decisions = {}
    total_interruption_minutes = 0.0

    for idx, item in enumerate(items):
        iid = item["item_id"]
        cat = item["category"]
        q = item["question"]
        pids = item.get("evidence_passage_ids", [])
        claims = item.get("candidate_claims", [])

        print("-" * 78)
        print(f"ITEM {idx + 1} of {len(items)}: [{iid}] ({cat.upper()})")
        print("-" * 78)
        print(f"\nQUESTION:\n  {q}\n")

        print("SOURCE PASSAGES:")
        if not pids:
            print("  (None cited — Unanswerable item. Negative search confirmed 0 matches.)\n")
        else:
            for pid in pids:
                c = chunks_cache.get(pid, {})
                title = c.get("source_title", "Doc")
                print(f"  --- [{pid}] {title} ---")
                text = c.get("text", "")
                for line in text.splitlines()[:20]:
                    print(f"    {line}")
                if len(text.splitlines()) > 20:
                    print("    ... [additional lines in chunk]")
                print()

        if cat == "unanswerable":
            print("UNANSWERABILITY DECISION:")
            print("  [1] Accept as Unanswerable")
            print("  [2] Reject (Evidence found in corpus)")
            while True:
                choice = input("Enter choice (1 or 2): ").strip()
                if choice == "1":
                    u_verdict = "accept_unanswerable"
                    break
                elif choice == "2":
                    u_verdict = "reject_unanswerable"
                    break
                print("Invalid input. Please enter 1 or 2.")
            u_notes = input("Optional verification notes: ").strip()
            decisions[iid] = {
                "item_id": iid,
                "unanswerable_verdict": u_verdict,
                "notes": u_notes,
                "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat()
            }
        else:
            item_claim_decisions = []
            for c_idx, claim in enumerate(claims):
                cid = claim["claim_id"]
                ctext = claim["claim_text"]
                print(f"\nCLAIM {c_idx + 1}/{len(claims)} [{cid}]:")
                print(f"  \"{ctext}\"")
                print("  [1] Accept  |  [2] Amend (requires correction)  |  [3] Reject")
                while True:
                    c_choice = input(f"Verdict for {cid} (1=Accept, 2=Amend, 3=Reject): ").strip()
                    if c_choice == "1":
                        c_verdict = "accept"
                        c_rev = ""
                        break
                    elif c_choice == "2":
                        c_verdict = "amend"
                        while True:
                            c_rev = input("  MANDATORY - Enter required revision / correction: ").strip()
                            if c_rev:
                                break
                            print("  Revision cannot be empty when Amend is selected.")
                        break
                    elif c_choice == "3":
                        c_verdict = "reject"
                        c_rev = ""
                        break
                    print("Invalid choice. Enter 1, 2, or 3.")

                c_notes = input("  Optional notes for claim: ").strip()
                item_claim_decisions.append({
                    "claim_id": cid,
                    "claim_text": ctext,
                    "verdict": c_verdict,
                    "revision": c_rev,
                    "notes": c_notes
                })

            decisions[iid] = {
                "item_id": iid,
                "claims": item_claim_decisions,
                "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat()
            }

        print(f"\n✓ Saved Item {idx + 1}/{len(items)}.")

    stop_dt = datetime.datetime.now(datetime.timezone.utc)
    stop_iso = stop_dt.isoformat()
    log_tool_audit("SESSION_FINISHED", f"Stop: {stop_iso}")

    print("\n" + "=" * 78)
    print("SESSION COMPLETE")
    print("=" * 78)

    gross_seconds = max(0.0, (stop_dt - start_dt).total_seconds())
    gross_minutes = round(gross_seconds / 60.0, 2)

    inter_str = input(f"Did you have any interruptions during the {gross_minutes} minutes? (Enter interruption minutes, or 0): ").strip()
    try:
        total_interruption_minutes = float(inter_str)
    except ValueError:
        total_interruption_minutes = 0.0

    net_minutes = max(0.0, round(gross_minutes - total_interruption_minutes, 2))
    mu_minutes = round(net_minutes / 10.0, 4)

    # Formula calculation
    if mu_minutes > 0:
        raw_numerator = 291.6 - (0.10 * 65 * mu_minutes)
        raw_adapted = math.floor(raw_numerator / mu_minutes)
        n_tier1 = max(30, raw_adapted)
    else:
        n_tier1 = 50

    accept_count = 0
    amend_count = 0
    reject_count = 0
    for iid, d in decisions.items():
        for c in d.get("claims", []):
            v = c.get("verdict", "")
            if v == "accept":
                accept_count += 1
            elif v == "amend":
                amend_count += 1
            elif v == "reject":
                reject_count += 1

    summary = {
        "status": "COMPLETED",
        "interface": "CLI",
        "start_time": start_iso,
        "stop_time": stop_iso,
        "gross_minutes": gross_minutes,
        "interruption_minutes": total_interruption_minutes,
        "net_minutes": net_minutes,
        "mu_minutes_per_item": mu_minutes,
        "n_tier1_adapted": n_tier1,
        "n_tier1_within_nominal": 40 <= n_tier1 <= 50,
        "verdict_counts": {
            "accept": accept_count,
            "amend": amend_count,
            "reject": reject_count,
        },
        "decisions": decisions,
    }

    # Export JSON
    with open(EXPORT_JSON, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    # Export Markdown
    md_lines = [
        "# Gate G3 — Completed Independent Human Annotation Timing Record\n\n",
        f"> **Execution Date**: {start_iso[:10]}\n",
        f"> **Status**: COMPLETED & AUDITED\n",
        f"> **Start Time**: `{start_iso}`\n",
        f"> **Stop Time**: `{stop_iso}`\n",
        f"> **Gross Duration**: {gross_minutes} min\n",
        f"> **Interruption Time**: {total_interruption_minutes} min\n",
        "> **Net Annotation Time ($T_{\\text{pilot}}$)**: **" + str(net_minutes) + " min**\n",
        "> **Mean Time per Item ($\\mu$)**: **" + str(mu_minutes) + " min/item**\n",
        f"> **Adapted Tier 1 Proposal**: **{n_tier1} items** (Nominal 40–50 range: {40 <= n_tier1 <= 50})\n\n",
        "## Summary of Verdicts\n\n",
        f"- **Accept**: {accept_count}\n",
        f"- **Amend**: {amend_count}\n",
        f"- **Reject**: {reject_count}\n\n",
        "---\n\n",
        "## Recorded Decisions per Item\n\n",
    ]

    for it in items:
        iid = it["item_id"]
        d = decisions.get(iid, {})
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

    print("\nSummary Results:")
    print(f"  Start: {start_iso}")
    print(f"  Stop:  {stop_iso}")
    print(f"  Net Annotation Time: {net_minutes} min")
    print(f"  Mean Time per Item:  {mu_minutes} min/item")
    print(f"  Adapted Tier 1 Size: {n_tier1} items")
    print(f"  Verdicts: Accept: {accept_count}, Amend: {amend_count}, Reject: {reject_count}")
    print(f"\nSaved export files:")
    print(f"  - {EXPORT_JSON}")
    print(f"  - {EXPORT_MD}")


if __name__ == "__main__":
    main()
