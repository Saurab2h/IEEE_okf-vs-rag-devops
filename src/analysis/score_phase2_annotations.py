#!/usr/bin/env python3
"""
Phase 2 Annotation Scorer:
  1) Untruncated Tier 1 Re-Annotation (19 items, Rater 1 vs Rater 2)
  2) 50-Item Blinded Two-Rater Judge Validation (Rater 1, Rater 2, LLMJudge)
"""

import argparse
import json
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.analysis.kappa_calculator import compute_agreement


def parse_tier1_sheet(path: Path) -> dict[str, str]:
    text = path.read_text()
    blocks = re.split(r"^### Item \d+ of \d+ — `([^`]+)`", text, flags=re.M)[1:]
    out = {}
    for i in range(0, len(blocks), 2):
        iid, body = blocks[i], blocks[i + 1]
        acc = bool(re.search(r"\[[xX]\]\s*\*\*Accept\*\*", body))
        amd = bool(re.search(r"\[[xX]\]\s*\*\*Amend\*\*", body))
        rej = bool(re.search(r"\[[xX]\]\s*\*\*Reject\*\*", body))
        if sum([acc, amd, rej]) == 1:
            out[iid] = "ACCEPT" if acc else ("AMEND" if amd else "REJECT")
    return out


def parse_judge50_sheet(path: Path) -> dict[str, str]:
    text = path.read_text()
    blocks = re.split(r"^### (JV-\d+)\s+", text, flags=re.M)[1:]
    out = {}
    for i in range(0, len(blocks), 2):
        jid, body = blocks[i], blocks[i + 1]
        sup = bool(re.search(r"\[[xX]\]\s*Entails\s*\(1\)", body))
        err = bool(re.search(r"\[[xX]\]\s*Does not entail\s*\(0\)", body))
        if sum([sup, err]) == 1:
            out[jid] = "1" if sup else "0"
    return out


def main():
    parser = argparse.ArgumentParser(description="Score Phase 2 untruncated Tier 1 & 50-item judge worksheets")
    parser.add_argument("--tier1_r1", default="data/benchmark/G3_tier1_untruncated_reannotation.md")
    parser.add_argument("--tier1_r2", default="data/benchmark/G3_tier1_untruncated_reannotation_rater2.md")
    parser.add_argument("--judge_r1", default="data/benchmark/G12_judge_validation_50_rater1.md")
    parser.add_argument("--judge_r2", default="data/benchmark/G12_judge_validation_50_rater2.md")
    parser.add_argument("--judge_key", default="data/benchmark/G12_judge_validation_50_key.json")
    parser.add_argument("--out", default="runs/g10_confirmatory_final/phase2_human_metrics.json")
    args = parser.parse_args()

    res = {}
    p_t1_r1, p_t1_r2 = ROOT / args.tier1_r1, ROOT / args.tier1_r2
    if p_t1_r1.exists() and p_t1_r2.exists():
        r1 = parse_tier1_sheet(p_t1_r1)
        r2 = parse_tier1_sheet(p_t1_r2)
        if len(r1) == 19 and len(r2) == 19:
            res["tier1_untruncated_kappa"] = compute_agreement(r1, r2)
        else:
            res["tier1_untruncated_status"] = f"incomplete: r1={len(r1)}/19, r2={len(r2)}/19"

    p_j1, p_j2, p_jk = ROOT / args.judge_r1, ROOT / args.judge_r2, ROOT / args.judge_key
    if p_j1.exists() and p_j2.exists() and p_jk.exists():
        j1 = parse_judge50_sheet(p_j1)
        j2 = parse_judge50_sheet(p_j2)
        key_items = json.loads(p_jk.read_text())["items"]
        llm = {it["review_id"]: ("1" if it["judge_entails"] else "0") for it in key_items}
        if len(j1) == 50 and len(j2) == 50:
            res["judge50_rater1_vs_rater2"] = compute_agreement(j1, j2)
            res["judge50_rater1_vs_llm"] = compute_agreement(j1, llm)
            res["judge50_rater2_vs_llm"] = compute_agreement(j2, llm)
        else:
            res["judge50_status"] = f"incomplete: r1={len(j1)}/50, r2={len(j2)}/50"

    out_path = ROOT / args.out
    out_path.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
