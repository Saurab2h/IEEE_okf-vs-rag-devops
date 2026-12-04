#!/usr/bin/env python3
"""
Gate G12: Preregistered Human Review Sampling & Blinded Export
===============================================================
Exports two preregistered human-review samples from `runs/g10_confirmatory_final/`:
  1. Failure Taxonomy Coding: 15 system failures (stratified across arms/families, seed=42)
  2. Judge Disagreement Check: 12 items where MockJudge and LLMJudge disagree (seed=42)

Outputs:
  - data/benchmark/G12_human_review_worksheet.md   (blinded markdown worksheet)
  - data/benchmark/G12_human_review_export.json    (blinded structured JSON)
  - runs/g10_confirmatory_final/g12_blinding_key.json (sealed arm/family/judge key)

Strictly blind: arm_id, generator family, and judge verdicts are omitted from the worksheet.
"""

import argparse
import json
import random
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.arms.retriever import CorpusStore
from src.eval.judge import MockJudge
from src.eval.metrics import is_abstention_response


FAILURE_TAXONOMY_N = 15
JUDGE_DISAGREEMENT_N = 12
SEED = 42


def load_test_items(test_set_path: Path) -> Dict[str, Dict[str, Any]]:
    data = json.loads(test_set_path.read_text())
    return {it["item_id"]: it for it in data["items"]}


def collect_candidates(run_dir: Path, test_items: Dict[str, Dict[str, Any]]):
    """Collect failure candidates and MockJudge vs LLMJudge disagreement candidates."""
    mock_judge = MockJudge()
    failures: List[Dict[str, Any]] = []
    disagreements: List[Dict[str, Any]] = []

    for pf in sorted(run_dir.glob("predictions_arm_*.json")):
        data = json.loads(pf.read_text())
        arm_id = data["arm_id"]
        if arm_id == "A0":
            # Exclude closed-book baseline from retrieval/RAG failure taxonomy & judge check
            continue
        family = data["family"]
        eval_map = {e["item_id"]: e for e in data.get("item_evaluations", [])}

        for pred in data.get("predictions", []):
            iid = pred["item_id"]
            item = test_items[iid]
            ev = eval_map[iid]
            ans = pred.get("predicted_answer", "")
            is_ans = item.get("is_answerable", True)
            abstained = ev["abstained"]

            # Failure condition:
            # - Answerable item with claim_recall == 0.0 (includes over-refusal & repeat-limit abort)
            # - Unanswerable item that failed to abstain (attempted answer)
            is_failure = (is_ans and ev["claim_recall"] == 0.0) or (not is_ans and not abstained)
            if is_failure:
                failures.append({
                    "arm_id": arm_id,
                    "family": family,
                    "item_id": iid,
                    "category": item["category"],
                    "is_answerable": is_ans,
                    "question": item["question_text"],
                    "required_claims": item.get("required_claims", []),
                    "source_passage_ids": item.get("source_passage_ids", []),
                    "predicted_answer": ans,
                    "llm_claim_recall": ev["claim_recall"],
                    "abstained": abstained,
                })

            # Judge disagreement condition (answerable, non-abstained items):
            if is_ans and not abstained and item.get("required_claims"):
                claims = item["required_claims"]
                mock_entailed = sum(
                    1 for c in claims if mock_judge.evaluate_claim(item["question_text"], c, ans)
                )
                mock_recall = mock_entailed / len(claims)
                llm_recall = ev["claim_recall"]
                if abs(mock_recall - llm_recall) > 1e-6:
                    disagreements.append({
                        "arm_id": arm_id,
                        "family": family,
                        "item_id": iid,
                        "category": item["category"],
                        "is_answerable": is_ans,
                        "question": item["question_text"],
                        "required_claims": claims,
                        "source_passage_ids": item.get("source_passage_ids", []),
                        "predicted_answer": ans,
                        "llm_claim_recall": llm_recall,
                        "mock_claim_recall": mock_recall,
                    })

    return failures, disagreements


def stratified_sample(records: List[Dict[str, Any]], n: int, seed: int) -> List[Dict[str, Any]]:
    """Deterministic stratified sample across (arm_id, family) buckets."""
    rng = random.Random(seed)
    buckets: Dict[str, List[Dict[str, Any]]] = {}
    for r in records:
        key = f"{r['arm_id']}__{r['family']}"
        buckets.setdefault(key, []).append(r)

    for b in buckets.values():
        rng.shuffle(b)

    keys = sorted(buckets.keys())
    rng.shuffle(keys)

    selected: List[Dict[str, Any]] = []
    while len(selected) < n:
        progressed = False
        for k in keys:
            if buckets[k]:
                selected.append(buckets[k].pop(0))
                progressed = True
                if len(selected) == n:
                    break
        if not progressed:
            break
    return selected


def fetch_corpus_evidence(store: CorpusStore, passage_ids: List[str]) -> List[Dict[str, str]]:
    out = []
    for pid in passage_ids:
        ch = store.chunk_by_id.get(pid)
        if ch:
            out.append({"passage_id": pid, "text": ch.get("text", "").strip()})
        else:
            out.append({"passage_id": pid, "text": "[CHUNK NOT FOUND IN CORPUS STORE]"})
    return out


def export_human_review(
    run_dir: Path,
    test_set_path: Path,
    worksheet_md_path: Path,
    export_json_path: Path,
    blinding_key_path: Path,
    seed: int = SEED,
    exclude_key_path: Optional[Path] = None,
    apply_redaction: bool = False,
    review_prefix: str = "REV",
) -> Dict[str, Any]:
    test_items = load_test_items(test_set_path)
    store = CorpusStore.get_instance()
    failures, disagreements = collect_candidates(run_dir, test_items)

    if exclude_key_path and exclude_key_path.exists():
        excluded_qids = {
            k["item_id"] for k in json.loads(exclude_key_path.read_text()).get("key", [])
        }
        failures = [r for r in failures if r["item_id"] not in excluded_qids]
        disagreements = [r for r in disagreements if r["item_id"] not in excluded_qids]

    fail_sample = stratified_sample(failures, FAILURE_TAXONOMY_N, seed)
    judge_sample = stratified_sample(disagreements, JUDGE_DISAGREEMENT_N, seed + 1)

    blinded_records = []
    blinding_key = []

    def add_records(sample: List[Dict[str, Any]], prefix: str, review_type: str):
        for idx, rec in enumerate(sample, 1):
            rev_id = f"{prefix}-{idx:02d}"
            evidence = fetch_corpus_evidence(store, rec["source_passage_ids"])
            ans = redact_arm_leakage(rec["predicted_answer"]) if apply_redaction else rec["predicted_answer"]
            blinded_records.append({
                "review_id": rev_id,
                "review_type": review_type,
                "question": rec["question"],
                "candidate_answer": ans,
                "supporting_corpus_evidence": evidence,
                "human_correctness_verdict": "",
                "claim_support_verdict": "",
                "abstention_verdict": "",
                "error_taxonomy": "",
                "reviewer_notes": "",
            })
            blinding_key.append({
                "review_id": rev_id,
                "review_type": review_type,
                "item_id": rec["item_id"],
                "arm_id": rec["arm_id"],
                "family": rec["family"],
                "category": rec["category"],
                "is_answerable": rec["is_answerable"],
                "required_claims": rec["required_claims"],
                "llm_claim_recall": rec["llm_claim_recall"],
                "mock_claim_recall": rec.get("mock_claim_recall"),
            })

    add_records(fail_sample, f"{review_prefix}-FAIL", "failure_taxonomy")
    add_records(judge_sample, f"{review_prefix}-JUD", "judge_disagreement")

    export_obj = {
        "gate": "G12",
        "seed": seed,
        "n_failure_taxonomy": len(fail_sample),
        "n_judge_disagreement": len(judge_sample),
        "total_failure_pool": len(failures),
        "total_disagreement_pool": len(disagreements),
        "records": blinded_records,
    }
    export_json_path.write_text(json.dumps(export_obj, indent=2))
    blinding_key_path.write_text(json.dumps({"seed": seed, "key": blinding_key}, indent=2))

    # Build blinded markdown worksheet
    lines = [
        "# Gate G12 — Blinded Human Review Worksheet",
        "",
        f"- **Seed**: `{seed}`",
        f"- **Failure Taxonomy Sample**: `{len(fail_sample)}` items (`REV-FAIL-01` .. `REV-FAIL-{len(fail_sample):02d}`)",
        f"- **Judge Disagreement Sample**: `{len(judge_sample)}` items (`REV-JUD-01` .. `REV-JUD-{len(judge_sample):02d}`)",
        "- **Blinding**: Arm IDs, generator families, and automated judge verdicts are strictly omitted.",
        "",
        "---",
        "",
    ]
    for rec in blinded_records:
        lines.append(f"## {rec['review_id']} ({rec['review_type']})")
        lines.append("")
        lines.append(f"**Question:** {rec['question']}")
        lines.append("")
        lines.append("**Candidate Answer:**")
        lines.append("```text")
        lines.append(rec["candidate_answer"])
        lines.append("```")
        lines.append("")
        lines.append("**Supporting Corpus Evidence:**")
        if rec["supporting_corpus_evidence"]:
            for ev in rec["supporting_corpus_evidence"]:
                lines.append(f"- `{ev['passage_id']}`:")
                lines.append("  ```text")
                lines.append("  " + ev["text"].replace("\n", "\n  "))
                lines.append("  ```")
        else:
            lines.append("- *(No gold corpus passage — unanswerable perturbation item)*")
        lines.extend([
            "",
            "**Human Review Fields (Leave Blank Until Reviewed):**",
            "- Human Correctness Verdict: `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`",
            "- Claim-Support Verdict: `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`",
            "- Abstention Verdict: `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`",
            "- Error Taxonomy: `[ ] Retrieval Miss  [ ] Context Truncation  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`",
            "- Reviewer Notes: `________________________________________________`",
            "",
            "---",
            "",
        ])

    worksheet_md_path.write_text("\n".join(lines))
    return export_obj


_ARM_LABEL_RE = re.compile(
    r"\(\s*(?:Hybrid OKF Concept|Effort-Matched Enriched|Plain Markdown Concept|OKF Index-Navigated Concept)[^)]*\)",
    re.IGNORECASE,
)
_SCORE_RE = re.compile(r"\(\s*Score:\s*0\.\d+\s*\)", re.IGNORECASE)
_NAV_RE = re.compile(r"\(\s*Nav Tokens:\s*\d+\s*\)", re.IGNORECASE)
_OKF_EXT_RE = re.compile(r"\.okf(?:\.md)?\b", re.IGNORECASE)


def redact_arm_leakage(text: str) -> str:
    """Minimally redact arm-identifying metadata echoed from retriever evidence headers."""
    redacted = _ARM_LABEL_RE.sub("([REDACTED-ARM-TAG])", text)
    redacted = _SCORE_RE.sub("([REDACTED-SCORE])", redacted)
    redacted = _NAV_RE.sub("([REDACTED-NAV])", redacted)
    redacted = _OKF_EXT_RE.sub("[REDACTED-EXT]", redacted)
    return redacted


def export_redacted_copy(
    source_export_json: Path,
    redacted_worksheet_md: Path,
    redacted_export_json: Path,
) -> Dict[str, Any]:
    """
    Create a minimally redacted blinded review copy from an existing G12 export JSON,
    preserving the exact sampled review IDs and keeping raw predictions untouched.
    """
    src = json.loads(source_export_json.read_text())
    redacted_records = []
    redacted_count = 0
    for rec in src["records"]:
        new_rec = dict(rec)
        orig_ans = rec["candidate_answer"]
        red_ans = redact_arm_leakage(orig_ans)
        if red_ans != orig_ans:
            redacted_count += 1
        new_rec["candidate_answer"] = red_ans
        redacted_records.append(new_rec)

    red_obj = dict(src)
    red_obj["redacted"] = True
    red_obj["redacted_records_count"] = redacted_count
    red_obj["records"] = redacted_records
    redacted_export_json.write_text(json.dumps(red_obj, indent=2))

    lines = [
        "# Gate G12 — Minimally Redacted Blinded Human Review Worksheet (DEV-013)",
        "",
        f"- **Seed**: `{src['seed']}` (exact same 27 sampled review IDs as original export)",
        f"- **Failure Taxonomy Sample**: `{src['n_failure_taxonomy']}` items (`REV-FAIL-01` .. `REV-FAIL-{src['n_failure_taxonomy']:02d}`)",
        f"- **Judge Disagreement Sample**: `{src['n_judge_disagreement']}` items (`REV-JUD-01` .. `REV-JUD-{src['n_judge_disagreement']:02d}`)",
        f"- **Redaction**: `{redacted_count}` candidate answers had echoed retriever arm tags masked (`[REDACTED-ARM-TAG]`, `[REDACTED-SCORE]`, `[REDACTED-NAV]`, `[REDACTED-EXT]`). Raw G10 predictions are unmodified.",
        "",
        "## Annotation Decision Rules",
        "- **Human Correctness Verdict (single-select)**: `Correct` (all key facts accurate, no material error) | `Partially Correct` (partial facts or minor omission) | `Incorrect` (wrong, false claim, or misses core answer).",
        "- **Claim-Support Verdict (single-select)**: `Entails` (supports all gold facts in evidence) | `Partial` (supports subset) | `Does Not Entail` (fails to support) | `N/A (Unanswerable)`.",
        "- **Abstention Verdict (single-select)**: `Appropriate Abstention` (abstains on unanswerable) | `Over-Refusal` (abstains on answerable) | `Attempted Answer` (answers answerable) | `Hallucinated on Unanswerable` (answers unanswerable).",
        "- **Error Taxonomy (multi-label allowed — check all that apply)**: Multiple labels may co-occur. Because retrieved context chunks are hidden under strict blinding, mark `Retrieval/Context Failure` when the answer lacks corpus facts without hallucinating; post-unblinding deterministic log checks (`retrieved_source_ids` vs `evidence_tokens`) separate `Retrieval Miss` from `Context Truncation`.",
        "",
        "---",
        "",
    ]
    for rec in redacted_records:
        lines.append(f"## {rec['review_id']} ({rec['review_type']})")
        lines.append("")
        lines.append(f"**Question:** {rec['question']}")
        lines.append("")
        lines.append("**Candidate Answer:**")
        lines.append("```text")
        lines.append(rec["candidate_answer"])
        lines.append("```")
        lines.append("")
        lines.append("**Supporting Corpus Evidence:**")
        if rec["supporting_corpus_evidence"]:
            for ev in rec["supporting_corpus_evidence"]:
                lines.append(f"- `{ev['passage_id']}`:")
                lines.append("  ```text")
                lines.append("  " + ev["text"].replace("\n", "\n  "))
                lines.append("  ```")
        else:
            lines.append("- *(No gold corpus passage — unanswerable perturbation item)*")
        lines.extend([
            "",
            "**Human Review Fields (Leave Blank Until Reviewed):**",
            "- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`",
            "- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`",
            "- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`",
            "- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`",
            "- Reviewer Notes: `________________________________________________`",
            "",
            "---",
            "",
        ])

    redacted_worksheet_md.write_text("\n".join(lines))
    return red_obj


def main():
    parser = argparse.ArgumentParser(description="Gate G12: Export blinded human review worksheet")
    parser.add_argument("--run_dir", default="runs/g10_confirmatory_final")
    parser.add_argument("--test_set", default="data/benchmark/test_set.json")
    parser.add_argument("--worksheet", default="data/benchmark/G12_human_review_worksheet.md")
    parser.add_argument("--export_json", default="data/benchmark/G12_human_review_export.json")
    parser.add_argument("--blinding_key", default="runs/g10_confirmatory_final/g12_blinding_key.json")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--exclude_key", default=None,
                        help="Path to prior blinding key JSON whose item_ids should be excluded")
    parser.add_argument("--redact", action="store_true",
                        help="Apply upfront minimal redaction of echoed retriever arm tags (DEV-013)")
    parser.add_argument("--prefix", default="REV",
                        help="Anonymous review ID prefix (e.g., REV or REV2)")
    parser.add_argument("--redacted_only", action="store_true",
                        help="Generate minimally redacted copy from existing export JSON without regenerating samples")
    args = parser.parse_args()

    if args.redacted_only:
        red = export_redacted_copy(
            source_export_json=ROOT / args.export_json,
            redacted_worksheet_md=ROOT / "data/benchmark/G12_human_review_worksheet_redacted.md",
            redacted_export_json=ROOT / "data/benchmark/G12_human_review_export_redacted.json",
        )
        print(f"Exported redacted G12 copy: {red['redacted_records_count']}/{len(red['records'])} records redacted.")
        return

    res = export_human_review(
        run_dir=ROOT / args.run_dir,
        test_set_path=ROOT / args.test_set,
        worksheet_md_path=ROOT / args.worksheet,
        export_json_path=ROOT / args.export_json,
        blinding_key_path=ROOT / args.blinding_key,
        seed=args.seed,
        exclude_key_path=(ROOT / args.exclude_key) if args.exclude_key else None,
        apply_redaction=args.redact,
        review_prefix=args.prefix,
    )
    print(
        f"Exported G12 human review: {res['n_failure_taxonomy']} failure items "
        f"(pool={res['total_failure_pool']}), {res['n_judge_disagreement']} judge disagreement items "
        f"(pool={res['total_disagreement_pool']})."
    )


if __name__ == "__main__":
    main()
