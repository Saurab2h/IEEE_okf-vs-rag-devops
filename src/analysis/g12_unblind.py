#!/usr/bin/env python3
"""
Gate G12: Unblinding, Deterministic Miss-vs-Truncation Resolution, & Audit Summary
=================================================================================
Joins completed human verdicts (`G12_round2_human_verdicts.json`) with the sealed
blinding key (`g12_round2_blinding_key.json`) and G10 prediction logs.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def unblind_and_summarize(
    verdicts_path: Path,
    blinding_key_path: Path,
    run_dir: Path,
    test_set_path: Path,
    output_path: Path,
) -> Dict[str, Any]:
    verdicts_data = json.loads(verdicts_path.read_text())
    key_data = json.loads(blinding_key_path.read_text())
    test_items = {it["item_id"]: it for it in json.loads(test_set_path.read_text())["items"]}

    key_map = {k["review_id"]: k for k in key_data["key"]}
    # Load prediction metadata per (arm_id, family, item_id)
    pred_lookup: Dict[tuple, Dict[str, Any]] = {}
    for pf in sorted(run_dir.glob("predictions_arm_*.json")):
        d = json.loads(pf.read_text())
        arm, fam = d["arm_id"], d["family"]
        for p in d["predictions"]:
            pred_lookup[(arm, fam, p["item_id"])] = p

    joined: List[Dict[str, Any]] = []
    fail_taxonomy_counts: Counter = Counter()
    fail_by_arm: Dict[str, Counter] = {}
    jud_human_vs_llm = {"agree": 0, "disagree": 0}
    jud_human_vs_mock = {"agree": 0, "disagree": 0}

    for v in verdicts_data["verdicts"]:
        rid = v["review_id"]
        k = key_map[rid]
        arm, fam, iid = k["arm_id"], k["family"], k["item_id"]
        pred = pred_lookup.get((arm, fam, iid), {})
        gold_passages = test_items[iid].get("source_passage_ids", [])
        retrieved = pred.get("retrieved_source_ids", [])
        ev_tokens = pred.get("evidence_tokens", 0)

        # Deterministic retrieval diagnosis
        if not gold_passages:
            log_diagnosis = "unanswerable_no_gold_passage"
        elif any(gp in retrieved for gp in gold_passages):
            log_diagnosis = "gold_passage_retrieved"
        else:
            log_diagnosis = "retrieval_miss_in_log"

        rec = {
            **v,
            "review_type": k["review_type"],
            "item_id": iid,
            "arm_id": arm,
            "family": fam,
            "category": k["category"],
            "is_answerable": k["is_answerable"],
            "llm_claim_recall": k["llm_claim_recall"],
            "mock_claim_recall": k["mock_claim_recall"],
            "gold_source_passage_ids": gold_passages,
            "retrieved_source_ids": retrieved,
            "evidence_tokens": ev_tokens,
            "log_retrieval_diagnosis": log_diagnosis,
        }
        joined.append(rec)

        if k["review_type"] == "failure_taxonomy":
            for lbl in v["error_taxonomy"]:
                fail_taxonomy_counts[lbl] += 1
                fail_by_arm.setdefault(arm, Counter())[lbl] += 1
        elif k["review_type"] == "judge_disagreement":
            human_entails = 1 if v["claim_support"] in ("Entails", "Partial") else 0
            llm_entails = 1 if (k["llm_claim_recall"] or 0.0) >= 0.5 else 0
            mock_entails = 1 if (k["mock_claim_recall"] or 0.0) >= 0.5 else 0
            if human_entails == llm_entails:
                jud_human_vs_llm["agree"] += 1
            else:
                jud_human_vs_llm["disagree"] += 1
            if human_entails == mock_entails:
                jud_human_vs_mock["agree"] += 1
            else:
                jud_human_vs_mock["disagree"] += 1

    report = {
        "gate": "G12",
        "round": 2,
        "seed": key_data["seed"],
        "reviewer": verdicts_data["reviewer"],
        "n_total_reviewed": len(joined),
        "failure_taxonomy_summary": {
            "n_items": sum(1 for r in joined if r["review_type"] == "failure_taxonomy"),
            "counts_by_label": dict(fail_taxonomy_counts),
            "counts_by_arm": {a: dict(c) for a, c in sorted(fail_by_arm.items())},
        },
        "judge_disagreement_summary": {
            "n_items": sum(1 for r in joined if r["review_type"] == "judge_disagreement"),
            "human_vs_llm_judge": jud_human_vs_llm,
            "human_vs_mock_judge": jud_human_vs_mock,
        },
        "records": joined,
    }
    output_path.write_text(json.dumps(report, indent=2))
    return report


def main():
    parser = argparse.ArgumentParser(description="Unblind G12 Round 2 human review")
    parser.add_argument("--verdicts", default="data/benchmark/G12_round2_human_verdicts.json")
    parser.add_argument("--blinding_key", default="runs/g10_confirmatory_final/g12_round2_blinding_key.json")
    parser.add_argument("--run_dir", default="runs/g10_confirmatory_final")
    parser.add_argument("--test_set", default="data/benchmark/test_set.json")
    parser.add_argument("--output", default="runs/g10_confirmatory_final/g12_unblinded_report.json")
    args = parser.parse_args()

    rep = unblind_and_summarize(
        verdicts_path=ROOT / args.verdicts,
        blinding_key_path=ROOT / args.blinding_key,
        run_dir=ROOT / args.run_dir,
        test_set_path=ROOT / args.test_set,
        output_path=ROOT / args.output,
    )
    print("G12 Round 2 Unblinded Summary:")
    print("  Failure taxonomy:", rep["failure_taxonomy_summary"])
    print("  Judge disagreement:", rep["judge_disagreement_summary"])


if __name__ == "__main__":
    main()
