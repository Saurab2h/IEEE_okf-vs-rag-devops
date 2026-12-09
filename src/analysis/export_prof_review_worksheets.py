#!/usr/bin/env python3
"""
Export two human-review worksheets requested by Prof. B. Thangaraju:
1) data/benchmark/RQ3_20item_blinded_check_worksheet.md
   - 10 OKF items (from RQ3_fidelity_audit_worksheet.md) + 10 raw-chunk items
     (from RQ3_raw_chunk_audit_worksheet.md), source labels stripped and shuffled
     (seed=20261209), with hidden key in runs/g10_confirmatory_final/rq3_20item_blinded_key.json.
2) data/benchmark/RQ1_qwen_armB_nongold_10check.md
   - 10 sampled passes from the non-gold sibling-document passes in Arm B x Qwen
     (excluding A0 passes), showing the question, gold claims, loaded sibling OKF
     text (first 512 tokens), and Qwen's generated answer.
"""

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _parse_okf_40(path: Path):
    text = path.read_text()
    blocks = re.split(r"\n(?=## FID-\d+)", text)
    items = []
    for b in blocks:
        m_id = re.match(r"## (FID-\d+) \(`([^`]+)`\)", b)
        if not m_id:
            continue
        fid_id, doc_id = m_id.group(1), m_id.group(2)
        m_claim = re.search(r"\*\*Compiled Claim:\*\*\s*(.+)", b)
        claim = m_claim.group(1).strip() if m_claim else ""
        r1 = 1 if "[x] Fidelity Error (1)" in b else 0
        items.append({
            "orig_id": fid_id,
            "source_type": "okf",
            "doc_id": doc_id,
            "text": claim,
            "rater1_verdict": r1,
        })
    return items


def _parse_raw_40(path: Path):
    text = path.read_text()
    blocks = re.split(r"\n(?=## RAW-\d+)", text)
    items = []
    for b in blocks:
        m_id = re.match(r"## (RAW-\d+) \(`([^`]+)`\)", b)
        if not m_id:
            continue
        raw_id, chunk_id = m_id.group(1), m_id.group(2)
        m_txt = re.search(r"```text\n(.*?)\n```", b, flags=re.S)
        chunk_txt = m_txt.group(1).strip() if m_txt else ""
        r1 = 1 if "[x] Truncation / Boilerplate (1)" in b else 0
        items.append({
            "orig_id": raw_id,
            "source_type": "raw_chunk",
            "doc_id": chunk_id,
            "text": chunk_txt,
            "rater1_verdict": r1,
        })
    return items


def build_rq3_20item_blinded():
    okf_items = _parse_okf_40(ROOT / "data/benchmark/RQ3_fidelity_audit_worksheet.md")
    raw_items = _parse_raw_40(ROOT / "data/benchmark/RQ3_raw_chunk_audit_worksheet.md")
    assert len(okf_items) == 40, f"Expected 40 OKF items, got {len(okf_items)}"
    assert len(raw_items) == 40, f"Expected 40 raw items, got {len(raw_items)}"

    rng = random.Random(20261209)
    # Stratified 10 + 10 sample (preserving approximate issue/clean balance)
    okf_err = [x for x in okf_items if x["rater1_verdict"] == 1]
    okf_ok = [x for x in okf_items if x["rater1_verdict"] == 0]
    raw_err = [x for x in raw_items if x["rater1_verdict"] == 1]
    raw_ok = [x for x in raw_items if x["rater1_verdict"] == 0]

    samp_okf = rng.sample(okf_err, 7) + rng.sample(okf_ok, 3)
    samp_raw = rng.sample(raw_err, 4) + rng.sample(raw_ok, 6)
    combined = samp_okf + samp_raw
    rng.shuffle(combined)

    lines = [
        "# RQ3 — 20-Item Blinded Second-Rater Check (10 OKF + 10 Raw Chunks)",
        "",
        "> **Instructions for Rater 2 (Abhash Tiwari or Mannat Kaur Bagga):**",
        "> - Source labels (`OKF` vs. `Raw Chunk`) and Rater 1 verdicts are hidden and items are shuffled (`seed=20261209`).",
        "> - For each item, mark **exactly one** verdict:",
        ">   - `[x] Clean / Self-Contained (0)` — complete, factually self-contained technical statement/passage.",
        ">   - `[x] Truncation / Boilerplate (1)` — truncated mid-clause, missing prerequisite/context, or website/UI/diagram boilerplate.",
        "> - Do not consult Rater 1 or use AI tools.",
        "",
        "**Rater Name:** `_______________________`",
        "",
        "---",
        "",
    ]
    key_rows = []
    for idx, it in enumerate(combined, start=1):
        bid = f"BLIND-{idx:02d}"
        lines.append(f"## {bid}")
        lines.append("```text")
        lines.append(it["text"])
        lines.append("```")
        lines.append("- Verdict: `[ ] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`")
        lines.append("- Notes: ``")
        lines.append("")
        key_rows.append({
            "blind_id": bid,
            "orig_id": it["orig_id"],
            "source_type": it["source_type"],
            "doc_id": it["doc_id"],
            "rater1_verdict": it["rater1_verdict"],
        })

    out_ws = ROOT / "data/benchmark/RQ3_20item_blinded_check_worksheet.md"
    out_ws.write_text("\n".join(lines) + "\n")
    out_key = ROOT / "runs/g10_confirmatory_final/rq3_20item_blinded_key.json"
    out_key.write_text(json.dumps({"seed": 20261209, "items": key_rows}, indent=2) + "\n")
    print(f"Wrote {out_ws} and {out_key} ({len(key_rows)} items)")


def build_qwen_armB_nongold_10check():
    b_qwen = json.loads((ROOT / "runs/g10_confirmatory_final/predictions_arm_B_family_qwen.json").read_text())
    a0_qwen = json.loads((ROOT / "runs/g10_confirmatory_final/predictions_arm_A0_family_qwen.json").read_text())

    b_evals = {e["item_id"]: e for e in b_qwen["item_evaluations"]}
    a0_evals = {e["item_id"]: e for e in a0_qwen["item_evaluations"]}

    candidates = []
    for p in b_qwen["predictions"]:
        iid = p["item_id"]
        if not p["is_answerable"]:
            continue
        if b_evals[iid]["claim_recall"] < 0.999:
            continue
        gold_docs = {re.sub(r"_c\d+$", "", c) for c in p.get("gold_source_passage_ids", [])}
        ret_docs = {re.sub(r"_c\d+$", "", c) for c in p.get("retrieved_source_ids", [])}
        if gold_docs & ret_docs:
            continue  # hit gold doc
        candidates.append((p, sorted(gold_docs), sorted(ret_docs), a0_evals[iid]["claim_recall"] >= 0.999))

    # Prefer items that failed A0 (truly non-gold sibling passes, ~29/45)
    nongold_non_a0 = [c for c in candidates if not c[3]]
    rng = random.Random(20261209)
    sample10 = rng.sample(nongold_non_a0, min(10, len(nongold_non_a0)))

    lines = [
        "# RQ1 — Manual Check of 10 Non-Gold Sibling-Document Passes (Qwen 2.5 3B, Arm B)",
        "",
        f"> **Pool:** `{len(nongold_non_a0)}` Arm B x Qwen passes where retrieved docs did NOT include the gold document and A0 failed (sampled 10, `seed=20261209`).",
        "> **Task:** Check whether Qwen's passing answer is **truly supported by the loaded sibling OKF document(s)** (first 512 tokens) or comes from parametric memory / lenient judging.",
        "> **Verdict:** `[x] Supported by Loaded Doc (1)` or `[x] Parametric / Not in Loaded Doc (0)`",
        "",
        "---",
        "",
    ]
    for idx, (p, gdocs, rdocs, _) in enumerate(sample10, start=1):
        lines.append(f"## SIB-{idx:02d} (`{p['item_id']}`)")
        lines.append(f"**Question:** {p['question']}")
        lines.append(f"**Gold Docs:** `{', '.join(gdocs)}` | **Loaded Sibling Docs:** `{', '.join(rdocs)}`")
        lines.append("**Gold Claims:**")
        for c in p.get("gold_claims", []):
            lines.append(f"- {c}")
        lines.append(f"**Qwen Arm B Answer:** {p['predicted_answer']}")
        lines.append("**Loaded OKF File Excerpt (first 512 tokens = ~2,048 chars):**")
        for rd in rdocs[:2]:
            okf_path = ROOT / "data/okf_bundle/concepts" / f"{rd}.okf.md"
            excerpt = okf_path.read_text()[:2048] if okf_path.exists() else "(missing)"
            lines.append(f"```markdown\n# {rd}.okf.md\n{excerpt}\n```")
        lines.append("- Verdict: `[ ] Supported by Loaded Doc (1)`  `[ ] Parametric / Not in Loaded Doc (0)`")
        lines.append("- Notes: ``")
        lines.append("")

    out_path = ROOT / "data/benchmark/RQ1_qwen_armB_nongold_10check.md"
    out_path.write_text("\n".join(lines) + "\n")
    print(f"Wrote {out_path} ({len(sample10)} items from {len(nongold_non_a0)} candidates)")


if __name__ == "__main__":
    build_rq3_20item_blinded()
    build_qwen_armB_nongold_10check()
