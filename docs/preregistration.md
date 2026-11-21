# Pre-Registration — G0

**Study title:** Does Compiled Knowledge Stay Fresh? Update Propagation, Compilation Fidelity, and Maintenance Cost of OKF versus RAG for DevOps Assistants under Controlled Documentation Change.

**Version:** 1.0 (DRAFT — to be committed before any evaluation run)
**Date:** 2026-11-21
**Gate:** G0
**Authors:** [Anonymous for review]

> [!CAUTION]
> This document must be committed to git (and ideally uploaded to OSF or as a Zenodo preprint) **before any evaluation script is run on the test set.** The commit SHA constitutes the timestamp of the pre-registration. Do not modify hypotheses, metrics, or statistical tests after test-set evaluation begins.

---

## 1. Research Questions and Hypotheses

All hypotheses are two-sided (unless noted) with Holm-corrected alpha. TOST equivalence bounds are stated per RQ.

### RQ1 — Static quality under matched evidence-token budgets

**H1a (Two-sided):** Claim-level correctness differs across arms (A0, A, A+, B, C) on the static test set.
*Null:* All arms have equal correctness.

**H1b (Equivalence — pre-specified):** If the pairwise difference between any two arms falls within ±5 percentage points (pp) of correctness, we will declare equivalence (TOST with SESOI = 5 pp). We will report equivalence results alongside significance tests.

**Justification for SESOI = 5 pp:** A 5 pp difference in correctness is the smallest effect we consider operationally meaningful for a DevOps assistant (i.e., roughly 1 in 20 questions answered differently). This is a conservative bound; we report sensitivity at ±3 pp in an exploratory analysis.

### RQ2 — Freshness after typed changes under refresh policies

**H2a:** Stale-answer rate differs across arms and refresh policies (immediate, batch, never) after each change type (add, modify, delete, contradict, version).
*Null:* Stale-answer rate is the same for all arm × policy × change-type combinations.

**H2b:** Recovery rate (proportion of stale probes corrected within one refresh cycle) differs across arms.

**H2c:** Propagation latency (time from change event to first correct probe answer) is lower for immediate-refresh RAG than for OKF (B) with manual recompilation.
*Note:* This is a one-sided directional hypothesis based on the mechanism: RAG's re-index is expected to be faster than OKF's recompilation.

**H2d (Equivalence):** If stale-answer rates for A and B under immediate-refresh fall within ±5 pp, we declare equivalence.

### RQ3 — Compilation fidelity

**H3a:** The claim-level error rate of OKF-compiled concept files against their source passages differs from zero (one-sample test against zero).

**H3b:** OKF lint (broken links, sourceless claims, duplicate contradictions) detects a non-zero fraction of fidelity errors (sensitivity analysis).

### RQ4 — Maintenance economics

**H4a:** Cost per change event (tokens + GPU-seconds) differs across arms.
*Note:* This is descriptive/exploratory — no significance test is pre-registered for cost, as cost is measured, not estimated. We report exact measurements and derive a break-even model.

**H4b (Break-even model):** We will compute the number of change events N* at which the cumulative cost of OKF compilation equals that of RAG re-indexing, with BCa bootstrap CIs.

### RQ5 — Abstention

**H5a:** Abstention precision (correct abstentions / all abstentions) differs across arms on the unanswerable-question subset.

**H5b:** Abstention recall (correct abstentions / all truly unanswerable) differs across arms.

**H5c:** Over-refusal rate (abstaining on answerable questions) differs across arms.

**H5d (Zombie knowledge):** On questions whose sole supporting passage has been deleted from the corpus, compiled arms (B, C) have higher false-positive answer rate than retrieval arms (A, A+) under the never-refresh policy (one-sided directional hypothesis based on the mechanism: compiled content may persist after source deletion).

---

## 2. Metrics (pre-specified primary and secondary)

### Primary (deterministic)
| Metric | Definition | Applies to |
|---|---|---|
| Claim-level correctness | Fraction of required gold claims present in the system answer, averaged over questions | RQ1, RQ2 |
| Stale-answer rate | Fraction of post-change probe questions answered with pre-change information | RQ2 |
| Recovery rate | Fraction of stale probes corrected after one refresh cycle | RQ2 |
| Propagation latency | Wall time from change event to first correct answer (seconds); reported as p50 and p95 | RQ2 |
| Citation correctness | Fraction of citations that resolve to the cited source passage | RQ1 |
| Fidelity error rate | Claim-level errors in compiled OKF files vs. source passages, per 100 claims | RQ3 |
| Cost per change event | Tokens (input + output), GPU-seconds, wall time, human-minutes (logged) | RQ4 |
| Abstention precision | TP_abstain / (TP_abstain + FP_abstain) | RQ5 |
| Abstention recall | TP_abstain / (TP_abstain + FN_abstain) | RQ5 |
| Over-refusal rate | FP_abstain / all_answerable | RQ5 |

### Secondary (judge-based and retrieval)
| Metric | Definition | Notes |
|---|---|---|
| Faithfulness | Fraction of answer claims supported by cited sources (judge-scored) | Secondary; reported with/without judge |
| Unsupported-claim rate | Fraction of answer claims with no citation | Secondary |
| Judge correctness | Judge binary correct/incorrect per answer | Validated against human subset |
| p50/p95 latency | Query wall time | Logged but not primary |
| Total tokens per query | Input + output tokens per arm | Secondary cost metric |

---

## 3. Statistical Analysis Plan

**All tests are two-sided unless noted above. Holm correction applied to all pairwise tests within each RQ.**

### 3.1 RQ1 and RQ2 — Correctness and stale-answer rate
1. **Omnibus:** Cochran's Q test across all arms (paired observations = questions).
2. **Pairwise:** Exact McNemar's test for each pair of arms; Holm-adjusted p-values.
3. **Effect size:** Odds ratio from discordant pairs with BCa 95% CI (10,000 bootstrap iterations).
4. **Equivalence:** TOST (two one-sided tests) for each pre-specified pair; SESOI = 5 pp.
5. **Mixed-effects model:** Logistic regression with question as random effect and model family as fixed factor (to separate model-family effects from arm effects).
6. **Sensitivity:** Repeat primary tests at the two additional evidence-token budgets.

### 3.2 RQ2 — Latency and recovery
1. **Wilcoxon signed-rank** for pairwise latency comparisons; Cliff's delta as effect size.
2. **Kaplan-Meier curves** (time-to-reflect: time from change event to correct answer) per arm and change type; **log-rank test** for pairwise comparisons.

### 3.3 RQ3 — Fidelity error rate
1. One-sample binomial test: H0: error rate = 0.
2. Report raw counts, rate per 100 claims, and 95% Wilson CI.
3. Subsample agreement check on the taxonomy labels (20% of coded failures, kappa).

### 3.4 RQ4 — Cost
1. Report mean ± SD and total cost per arm per change event.
2. Break-even model: derive N* analytically; report BCa CI from bootstrap over per-event cost samples.
3. Dollar sensitivity analysis (labeled hypothetical, not primary).

### 3.5 RQ5 — Abstention
1. McNemar's test for pairwise precision and recall.
2. Zombie-knowledge: Fisher's exact test (one-sided per H5d).

### 3.6 Failure taxonomy
1. Code up to 100 failures per arm (actual count reported).
2. Two-coder agreement on 20% subsample; report Cohen's kappa.
3. All cross-tabulations are descriptive (exploratory).

---

## 4. Sample and Splits

| Set | Size (target) | Purpose |
|---|---|---|
| Dev | ~80 questions | Retrieval tuning; budget calibration; dry run |
| Test | ~300 questions | Pre-registered evaluation; frozen before any test run |
| Change probe set | ~40 changes × 3 probes = ~120 probe instances | RQ2 evaluation |
| Unanswerable subset | ~45 questions (~15% of test) | RQ5 evaluation |

**Freeze commitment:** The test set file hash (SHA-256) is recorded in `docs/STATE.md` before any test-set query is issued to any arm. This hash is listed in `docs/gates/G3_benchmark.md` and in the manuscript.

**Minimum detectable effect:** With n ≈ 300 paired observations, 80% power, two-sided alpha = 0.05 (Holm-adjusted for 10 pairwise tests → alpha ≈ 0.005), the minimum detectable odds ratio is approximately 1.6 (rough estimate; exact power analysis will be run with `scipy.stats` after pilot discordance rates are known at G3). If the honest MDE is larger than the SESOI, we pre-register the MDE and declare the study underpowered for the smallest effect of interest.

---

## 5. Exclusion and Stopping Rules

| Rule | Trigger | Action |
|---|---|---|
| Annotation quality | Kappa < 0.70 on claim-level correctness | Revise guidelines and re-annotate; do not freeze |
| Contamination | A0 correctness > 60% on test items (suggesting pre-training contamination) | Flag affected items; report subset analysis excluding high-A0 items |
| Compute shortfall | Cannot complete all arms within weekly quota | Follow descoping order: B-plain first, then reduce change events 40→30 |
| Run integrity failure | Config hash or git SHA mismatch | Reject run; re-run with correct config |

---

## 6. What Is Reported Regardless of Outcome

- All pre-registered tests, including null and negative results
- All equivalence test results (whether equivalence is established or not)
- The failure taxonomy (even if it shows no dominant failure mode)
- The cost and break-even model (regardless of which arm is cheaper)
- The decision framework (regardless of which arm wins)
- Any deviation from this pre-registration is documented in `docs/deviations.md` with reasons

---

## 7. Descoping Order

1. B-plain ablation (zero extra human cost; remove if compute runs out)
2. Domain 2 — not planned (already deferred)
3. Reduce change events: 40 → 30 (drop 2 per change type)
4. Reduce sensitivity sweeps: 3 budgets → 2 budgets
5. **Never cut:** Pre-registration, annotation quality threshold, matched budgets, A0, A+, test-set freeze, systematic literature search

---

## 8. Exploratory Analyses (not pre-registered; labeled in manuscript)

- Effect of question type (factual/procedural/diagnostic/multi-hop/unanswerable) on arm ordering
- Position-in-context effect for RAG arms (consistent with StaleBench finding)
- Size-of-change effect on staleness
- OKF lint effectiveness (what fraction of fidelity errors are caught by the linter)
- Dollar cost sensitivity analysis with stated list prices (hypothetical only)

---

## 9. Venue and AI-Use Disclosure

Target venue TBD. The human is responsible for:
- Verifying the venue's current AI-use policy
- Making any required disclosure in the submitted manuscript
- Verifying all citations before submission

The agent is responsible for:
- Generating a `make verify-citations` script that checks every DOI and arXiv ID
- Inserting all numbers via script, not by hand
- Flagging UNVERIFIED items until the human confirms them

---

## 10. Commit Requirement

> This file must be committed to git before any evaluation run. The commit SHA is the pre-registration timestamp. Record it here after committing:

**Pre-registration commit SHA:** `[TO BE FILLED AFTER COMMIT]`
**Pre-registration date:** `[TO BE FILLED AFTER COMMIT]`
