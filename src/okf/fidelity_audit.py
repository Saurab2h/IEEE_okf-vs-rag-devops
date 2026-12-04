#!/usr/bin/env python3
"""
RQ3: Compilation Fidelity & Two-Phase Double-Sampling Audit
===========================================================
1. Extracts atomic claims across compiled OKF concept files (data/okf_bundle/concepts/*.okf.md).
2. Screens claims against cited source chunks (heuristic or LLM auditor) -> compliant (0) / flagged (1).
3. Exports a blinded 40-claim stratified human audit worksheet (oversampling flagged claims).
4. Provides two-phase design-aware error-rate estimator with concept-file cluster bootstrap (10,000).
"""

import argparse
import json
import random
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.arms.retriever import CorpusStore
from src.eval.judge import MockJudge


def extract_okf_claims(bundle_dir: Path, store: CorpusStore) -> List[Dict[str, Any]]:
    """Extract candidate atomic claims from compiled OKF concept files."""
    concepts_dir = bundle_dir / "concepts"
    claims: List[Dict[str, Any]] = []
    for cf in sorted(concepts_dir.glob("*.okf.md")):
        cid = cf.stem.replace(".okf", "")
        text = cf.read_text()
        parts = text.split("---", 2)
        frontmatter = parts[1] if len(parts) >= 3 else ""
        body = parts[2].strip() if len(parts) >= 3 else text

        source_chunks = []
        for line in frontmatter.splitlines():
            s = line.strip()
            if s.startswith("- ") and "_c" in s:
                source_chunks.append(s[2:].strip("\"'"))

        # Split body into substantive claim sentences/bullets (>= 40 chars, skip markdown headers)
        for line in body.splitlines():
            clean = line.strip().lstrip("-* ").strip()
            if not clean or clean.startswith("#") or clean.startswith("```") or len(clean) < 40:
                continue
            claims.append({
                "claim_id": f"{cid}::c{len(claims)+1:04d}",
                "concept_id": cid,
                "claim_text": clean,
                "source_chunk_ids": source_chunks,
            })
    return claims


def screen_claims_heuristic(claims: List[Dict[str, Any]], store: CorpusStore) -> List[Dict[str, Any]]:
    """Screen each OKF claim against its cited source chunks using lexical entailment."""
    judge = MockJudge()
    screened = []
    for cl in claims:
        combined_src = " ".join(
            store.chunk_by_id[pid].get("text", "")
            for pid in cl["source_chunk_ids"]
            if pid in store.chunk_by_id
        )
        supported = judge.evaluate_claim("", cl["claim_text"], combined_src) if combined_src else False
        rec = dict(cl)
        rec["auditor_flag"] = 0 if supported else 1
        screened.append(rec)
    return screened


def export_fidelity_audit_sample(
    screened: List[Dict[str, Any]],
    store: CorpusStore,
    worksheet_md: Path,
    export_json: Path,
    n_sample: int = 40,
    seed: int = 42,
) -> Dict[str, Any]:
    """Stratified sample oversampling auditor-flagged claims (up to 50/50 split)."""
    rng = random.Random(seed)
    flagged = [c for c in screened if c["auditor_flag"] == 1]
    clean = [c for c in screened if c["auditor_flag"] == 0]
    rng.shuffle(flagged)
    rng.shuffle(clean)

    n_flag = min(len(flagged), n_sample // 2)
    n_clean = min(len(clean), n_sample - n_flag)
    sample = flagged[:n_flag] + clean[:n_clean]
    if len(sample) < n_sample:
        rem = [c for c in screened if c not in sample]
        rng.shuffle(rem)
        sample.extend(rem[: n_sample - len(sample)])
    rng.shuffle(sample)

    records = []
    lines = [
        "# RQ3 — OKF Claim-Fidelity Human Audit Worksheet",
        "",
        f"- **Total OKF Claims Screened**: `{len(screened)}` (flagged=`{len(flagged)}`, compliant=`{len(clean)}`)",
        f"- **Stratified Audit Sample**: `{len(sample)}` claims (`seed={seed}`)",
        "- **Human Verdict**: `[ ] Supported (0)  [ ] Fidelity Error (1)`",
        "",
        "---",
        "",
    ]
    for idx, cl in enumerate(sample, 1):
        aid = f"FID-{idx:02d}"
        src_texts = [
            {"passage_id": pid, "text": store.chunk_by_id[pid].get("text", "")[:400]}
            for pid in cl["source_chunk_ids"][:3]
            if pid in store.chunk_by_id
        ]
        records.append({
            "audit_id": aid,
            "claim_id": cl["claim_id"],
            "concept_id": cl["concept_id"],
            "claim_text": cl["claim_text"],
            "auditor_flag": cl["auditor_flag"],
            "source_evidence": src_texts,
            "human_error_verdict": "",
            "notes": "",
        })
        lines.append(f"## {aid} (`{cl['concept_id']}`)")
        lines.append(f"**Compiled Claim:** {cl['claim_text']}")
        lines.append("")
        for ev in src_texts:
            lines.append(f"- `{ev['passage_id']}`: `{ev['text'][:240].replace(chr(10), ' ')}`")
        lines.extend([
            "- Human Verdict: `[ ] Supported (0)  [ ] Fidelity Error (1)`",
            "- Notes: `________________________________`",
            "",
        ])

    export_obj = {
        "gate": "RQ3",
        "seed": seed,
        "total_claims": len(screened),
        "total_flagged": len(flagged),
        "n_sample": len(records),
        "records": records,
    }
    export_json.write_text(json.dumps(export_obj, indent=2))
    worksheet_md.write_text("\n".join(lines))
    return export_obj


def two_phase_cluster_bootstrap(
    screened: List[Dict[str, Any]],
    audited_records: List[Dict[str, Any]],
    n_resamples: int = 10000,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Design-aware two-phase estimator for OKF error rate per 100 claims
    with concept-file cluster bootstrap 95% CI.
    """
    audit_map = {r["claim_id"]: int(r["human_error_verdict"]) for r in audited_records if r["human_error_verdict"] in ("0", "1", 0, 1)}
    by_concept: Dict[str, List[Dict[str, Any]]] = {}
    for cl in screened:
        by_concept.setdefault(cl["concept_id"], []).append(cl)
    concepts = sorted(by_concept.keys())

    def estimate(cluster_list: List[str]) -> float:
        sub = [cl for c in cluster_list for cl in by_concept[c]]
        if not sub:
            return 0.0
        # Two-phase stratum weights (auditor_flag = 0 vs 1)
        total_err = 0.0
        for str_val in (0, 1):
            pop_str = [cl for cl in sub if cl["auditor_flag"] == str_val]
            aud_str = [audit_map[cl["claim_id"]] for cl in pop_str if cl["claim_id"] in audit_map]
            if pop_str:
                rate = (sum(aud_str) / len(aud_str)) if aud_str else float(str_val)
                total_err += len(pop_str) * rate
        return (total_err / len(sub)) * 100.0

    point = estimate(concepts)
    rng = random.Random(seed)
    boots = [estimate([rng.choice(concepts) for _ in range(len(concepts))]) for _ in range(n_resamples)]
    boots.sort()
    return {
        "n_concepts": len(concepts),
        "n_claims": len(screened),
        "error_per_100_claims": round(point, 2),
        "ci95": [round(boots[int(0.025 * n_resamples)], 2), round(boots[int(0.975 * n_resamples)], 2)],
    }


def main():
    parser = argparse.ArgumentParser(description="RQ3: OKF fidelity screening & 40-claim audit export")
    parser.add_argument("--bundle_dir", default="data/okf_bundle")
    parser.add_argument("--worksheet", default="data/benchmark/RQ3_fidelity_audit_worksheet.md")
    parser.add_argument("--export_json", default="data/benchmark/RQ3_fidelity_audit_export.json")
    parser.add_argument("--n_sample", type=int, default=40)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    store = CorpusStore.get_instance()
    claims = extract_okf_claims(ROOT / args.bundle_dir, store)
    screened = screen_claims_heuristic(claims, store)
    res = export_fidelity_audit_sample(
        screened=screened,
        store=store,
        worksheet_md=ROOT / args.worksheet,
        export_json=ROOT / args.export_json,
        n_sample=args.n_sample,
        seed=args.seed,
    )
    print(
        f"RQ3 screening complete: {res['total_claims']} OKF claims extracted "
        f"({res['total_flagged']} flagged), {res['n_sample']}-claim audit exported -> {args.worksheet}"
    )


if __name__ == "__main__":
    main()
