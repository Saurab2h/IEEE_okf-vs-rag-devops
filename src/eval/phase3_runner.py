#!/usr/bin/env python3
"""
Phase 3 Runner:
  1) Full-Content OKF Evaluation: B_full & C_full over data/okf_bundle_full/ (all 1,008 chunks)
  2) Oracle Routing Evaluation: B_oracle (truncated bundle) & B_full_oracle (full bundle)
  3) Independent Judge Re-Evaluation of Mistral 7B using qwen2.5:3b (zero new generations)

Usage:
  PYTHONPATH=. .venv/bin/python3 src/eval/phase3_runner.py --dry_run
  caffeinate -i env PYTHONPATH=. .venv/bin/python3 src/eval/phase3_runner.py
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.arms.backend import MockBackend, OllamaBackend
from src.arms.base import CANONICAL_PROMPT_TEMPLATE
from src.arms.retriever import HybridOKFRetriever, OKFIndexNavigator
from src.eval.judge import LLMJudge, MockJudge
from src.eval.metrics import is_abstention_response
from src.eval.g10_runner import GENERATOR_FAMILIES, JUDGE_CONFIG, TEST_SET_PATH
from src.analysis.g11_stats import exact_mcnemar, holm_step_down, paired_diff_90_ci, cochrans_q


def _eval_arm_on_items(
    arm_id: str,
    bundle_dir: Path,
    oracle: bool,
    items: List[dict],
    backend: Any,
    judge: Any,
) -> Dict[str, Any]:
    nav = OKFIndexNavigator(bundle_dir=str(bundle_dir)) if ("B" in arm_id and not oracle) else None
    ret_c = HybridOKFRetriever(bundle_dir=str(bundle_dir), top_k=2) if "C" in arm_id else None

    ans_recalls = []
    unans_abst = []
    over_ref = []
    hits_at_4 = []
    tot_tokens = []
    item_evals = []

    for it in items:
        iid = it["item_id"]
        q = it["question_text"]
        is_ans = bool(it["is_answerable"])
        gold_cids = it.get("source_passage_ids", [])
        gold_docs = {re.sub(r"_c\d+$", "", c) for c in gold_cids}

        nav_toks = 0
        if oracle:
            # Oracle routing: load gold document .okf.md directly (truncated to 512 tokens)
            loaded_docs = []
            parts = []
            for doc_id in sorted(gold_docs):
                p = bundle_dir / "concepts" / f"{doc_id}.okf.md"
                if p.exists():
                    loaded_docs.append(doc_id)
                    parts.append(f"[SOURCE: {doc_id}]\n{p.read_text()}")
            ev_text = "\n\n".join(parts)[: 512 * 4] if parts else "None"
            ret_docs = set(loaded_docs)
        elif "B" in arm_id:
            ev_text, cited_ids, _, nav_toks = nav.navigate(q, total_budget_tokens=512)
            ret_docs = set(cited_ids)
        else:
            ev_text, cited_ids, _ = ret_c.retrieve(q, budget_tokens=512)
            ret_docs = set(cited_ids)

        prompt = CANONICAL_PROMPT_TEMPLATE.format(
            evidence_slot=ev_text if ev_text.strip() else "None",
            question=q,
        )
        res = backend.generate(prompt)
        abstained = is_abstention_response(res.text)
        toks = res.total_tokens + nav_toks
        tot_tokens.append(toks)

        hit4 = 1.0 if (gold_docs and (ret_docs & gold_docs)) else 0.0
        if not oracle:
            hit4 = 1.0 if (gold_cids and (ret_docs & set(gold_cids))) else 0.0
        if is_ans:
            hits_at_4.append(hit4)
            req = it.get("required_claims", [])
            if req:
                passed = sum(1 for c in req if judge.evaluate_claim(q, c, res.text))
                rec = passed / len(req)
            else:
                rec = 0.0
            ans_recalls.append(rec)
            over_ref.append(1.0 if abstained else 0.0)
        else:
            rec = 0.0
            unans_abst.append(1.0 if abstained else 0.0)

        item_evals.append({
            "item_id": iid,
            "arm_id": arm_id,
            "is_answerable": is_ans,
            "abstained": abstained,
            "claim_recall": rec,
            "hit_at_4": hit4,
            "total_tokens": toks,
        })

    n_ans = len(ans_recalls)
    n_pass = sum(1 for r in ans_recalls if r >= 0.999)
    return {
        "arm_id": arm_id,
        "mean_claim_recall_pct": round(sum(ans_recalls) / max(1, n_ans) * 100.0, 1),
        "pass_count": n_pass,
        "n_answerable": n_ans,
        "hit_at_4": round(sum(hits_at_4) / max(1, len(hits_at_4)), 3),
        "abstention_accuracy": round(sum(unans_abst) / max(1, len(unans_abst)), 3),
        "over_refusal_rate": round(sum(over_ref) / max(1, len(over_ref)), 3),
        "mean_tokens": round(sum(tot_tokens) / max(1, len(tot_tokens)), 1),
        "item_evaluations": item_evals,
    }


def rejudge_mistral_with_qwen(
    mistral_dir: Path,
    items: List[dict],
    endpoint: str,
    dry_run: bool,
) -> Dict[str, Any]:
    cache_m = mistral_dir / "cache" / "mistral7b"
    cache_qjudge = mistral_dir / "cache" / "qwen_judge"
    cache_qjudge.mkdir(parents=True, exist_ok=True)
    m_cfg = GENERATOR_FAMILIES["mistral7b"]
    q_cfg = GENERATOR_FAMILIES["qwen"]

    if dry_run:
        gen_backend = MockBackend(cache_dir=str(cache_m), model_name=m_cfg["model_name"], model_digest=m_cfg["model_digest"])
        judge = MockJudge()
    else:
        gen_backend = OllamaBackend(endpoint=endpoint, model_name=m_cfg["model_name"], model_digest=m_cfg["model_digest"], cache_dir=str(cache_m))
        j_backend = OllamaBackend(endpoint=endpoint, model_name=q_cfg["model_name"], model_digest=q_cfg["model_digest"], cache_dir=str(cache_qjudge))
        judge = LLMJudge(backend=j_backend)

    # Reconstruct exact prompts for A0, A, A+, B, B_plain, C using existing pipeline
    from src.arms import get_arm
    from src.eval.g10_runner import ARM_CONFIGS

    arm_summaries = {}
    arm_evals = {}
    for arm_id in ["A0", "A", "A+", "B", "B_plain", "C"]:
        arm = get_arm(arm_id, backend=gen_backend, config=ARM_CONFIGS.get(arm_id, {}))
        ans_recs = []
        evals_map = {}
        for it in items:
            iid = it["item_id"]
            q = it["question_text"]
            ares = arm.answer(question_id=iid, question=q)
            if it["is_answerable"]:
                req = it.get("required_claims", [])
                rec = sum(1 for c in req if judge.evaluate_claim(q, c, ares.answer)) / len(req) if req else 0.0
                ans_recs.append(rec)
            else:
                rec = 0.0
            evals_map[iid] = {"is_answerable": it["is_answerable"], "claim_recall": rec}
        n_pass = sum(1 for r in ans_recs if r >= 0.999)
        arm_summaries[arm_id] = {
            "exact_recall_pct": round(sum(ans_recs) / max(1, len(ans_recs)) * 100.0, 1),
            "pass_count": n_pass,
            "n_answerable": len(ans_recs),
        }
        arm_evals[arm_id] = evals_map

    # Stats for mistral7b under qwen2.5:3b judge
    ans_ids = sorted(iid for iid, e in arm_evals["A+"].items() if e["is_answerable"])
    contrasts = []
    raw_ps = []
    for a1, a2 in [("A+", "B"), ("A+", "C"), ("B", "C"), ("A", "A+")]:
        y1 = [1 if arm_evals[a1][i]["claim_recall"] >= 0.999 else 0 for i in ans_ids]
        y2 = [1 if arm_evals[a2][i]["claim_recall"] >= 0.999 else 0 for i in ans_ids]
        st = exact_mcnemar(y1, y2)
        st["contrast"] = f"{a1} vs {a2}"
        st["ci90"] = list(paired_diff_90_ci(y1, y2))
        raw_ps.append(st["p_value"])
        contrasts.append(st)
    for st, hr in zip(contrasts, holm_step_down(raw_ps)):
        st.update(hr)
    mat = [[1 if arm_evals[a][i]["claim_recall"] >= 0.999 else 0 for a in ["A", "A+", "B", "C"]] for i in ans_ids]
    q_res = cochrans_q(mat)
    q_res["arms"] = ["A", "A+", "B", "C"]

    out = {
        "mode": "dry_run" if dry_run else "confirmatory",
        "generator": "mistral:7b",
        "independent_judge": "qwen2.5:3b",
        "arms": arm_summaries,
        "cochrans_q": q_res,
        "contrasts": contrasts,
    }
    if not dry_run:
        (mistral_dir / "summary_qwen_judge.json").write_text(json.dumps(out, indent=2))
    return out


def main():
    parser = argparse.ArgumentParser(description="Phase 3 Runner: B_full, C_full, B_oracle, and Qwen-judged Mistral 7B")
    parser.add_argument("--dry_run", action="store_true")
    parser.add_argument("--endpoint", default="http://localhost:11434")
    parser.add_argument("--out_dir", default="runs/phase3_okf_controls")
    args = parser.parse_args()

    out_dir = ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    items = json.loads(TEST_SET_PATH.read_text())["items"]

    # 1. Full-content OKF (B_full, C_full) + Oracle Routing (B_oracle, B_full_oracle)
    results = {}
    for fam in ["llama", "qwen"]:
        cfg = GENERATOR_FAMILIES[fam]
        cache_dir = out_dir / "cache" / fam
        cache_dir.mkdir(parents=True, exist_ok=True)
        if args.dry_run:
            backend = MockBackend(cache_dir=str(cache_dir), model_name=cfg["model_name"], model_digest=cfg["model_digest"])
            judge = MockJudge()
        else:
            backend = OllamaBackend(endpoint=args.endpoint, model_name=cfg["model_name"], model_digest=cfg["model_digest"], cache_dir=str(cache_dir))
            j_backend = OllamaBackend(endpoint=args.endpoint, model_name=JUDGE_CONFIG["model_name"], model_digest=JUDGE_CONFIG["model_digest"], cache_dir=str(out_dir / "cache" / "judge"))
            judge = LLMJudge(backend=j_backend)

        for arm_id, bdir, is_oracle in [
            ("B_full", ROOT / "data/okf_bundle_full", False),
            ("C_full", ROOT / "data/okf_bundle_full", False),
            ("B_oracle", ROOT / "data/okf_bundle", True),
            ("B_full_oracle", ROOT / "data/okf_bundle_full", True),
        ]:
            print(f"Running {arm_id} x {fam}...")
            r = _eval_arm_on_items(arm_id, bdir, is_oracle, items, backend, judge)
            results[f"{arm_id}__{fam}"] = {k: v for k, v in r.items() if k != "item_evaluations"}
            (out_dir / f"predictions_{arm_id}_{fam}.json").write_text(json.dumps(r, indent=2))

    summary = {
        "mode": "dry_run" if args.dry_run else "confirmatory",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "results": results,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    print("Saved Phase 3 OKF controls to", out_dir / "summary.json")

    # 2. Re-judge Mistral 7B with qwen2.5:3b
    print("Re-judging Mistral 7B with qwen2.5:3b...")
    m_res = rejudge_mistral_with_qwen(ROOT / "runs/g10_mistral7b", items, args.endpoint, args.dry_run)
    print("Saved Mistral 7B Qwen-judged summary:", m_res["arms"])


if __name__ == "__main__":
    main()
