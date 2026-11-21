# Pre-Registration — G0 (Revision 2)

**Study title:** Does Compiled Knowledge Stay Fresh? Update Propagation, Compilation Fidelity, and Maintenance Cost of OKF versus RAG for DevOps Assistants under Controlled Documentation Change.

**Version:** 2.0
**Date:** 2026-11-21
**Gate:** G0
**Authors:** [Anonymous for review]
**Changes from v1.0:** Revised sample sizes (100–120 test items, 60 dev items), SESOI raised to 10 pp to match honest statistical power, MDE section added, annotation plan updated (1 primary annotator + 1 volunteer for 35-item kappa subset), change-probe gold-answer plan added, venue kept open.

> [!CAUTION]
> This document must be committed to git **before any evaluation script is run on the test set.** The commit SHA is the pre-registration timestamp. Do not alter hypotheses, metrics, or statistical tests after test-set evaluation begins. Any deviation is recorded in `docs/deviations.md` with reasons.

---

## 1. Research Questions and Hypotheses

All hypotheses are two-sided (unless noted) with Holm correction. TOST bounds stated per RQ.

### RQ1 — Static quality under matched evidence-token budgets

**H1a (Two-sided):** Claim-level correctness differs across arms (A0, A, A+, B, C) on the static test set.
*Null:* All arms have equal correctness.

**H1b (Equivalence):** If the pairwise difference between any two arms falls within ±10 percentage points (pp) of correctness, we declare equivalence (TOST). SESOI = 10 pp.

**Justification for SESOI = 10 pp:** With n ≈ 110 paired test items (midpoint of 100–120), two-sided alpha = 0.05 Holm-adjusted for C(5,2) = 10 pairwise tests (effective per-test alpha ≈ 0.005), and assuming a discordance rate of 30% (conservative for DevOps QA), the minimum detectable odds ratio is approximately 3.0, corresponding to roughly 10 pp absolute difference in correctness rate (see §4 MDE for derivation). A 10 pp difference is also the smallest we deem operationally meaningful for a DevOps assistant: it means roughly 1 in 10 questions answered differently. We will report sensitivity results at SESOI = 7 pp (exploratory).

### RQ2 — Freshness after typed changes under refresh policies

**H2a:** Stale-answer rate differs across arms and refresh policies (immediate, batch, never) after each change type (add, modify, delete, contradict, version).

**H2b:** Recovery rate differs across arms after one refresh cycle.

**H2c (Directional):** Propagation latency is lower for immediate-refresh RAG (A) than for OKF (B) with manual recompilation, because RAG re-index is faster than LLM recompilation.

**H2d (Equivalence):** If stale-answer rates for A and B under immediate-refresh fall within ±10 pp, we declare equivalence.

### RQ3 — Compilation fidelity

**H3a:** Claim-level error rate of OKF-compiled concept files versus source passages differs from zero (one-sample binomial test).

**H3b:** OKF lint detects a non-zero fraction of fidelity errors (sensitivity analysis; descriptive).

### RQ4 — Maintenance economics

**H4a (Descriptive):** We report exact measurements of cost per change event (tokens, GPU-seconds, wall time, human-minutes) for each arm. No significance test is pre-registered for cost; it is measured, not estimated.

**H4b:** Break-even N* (number of change events at which OKF cumulative cost equals RAG cumulative cost) is computed analytically with BCa 95% bootstrap CI.

### RQ5 — Abstention

**H5a:** Abstention precision differs across arms on the unanswerable-question subset.
**H5b:** Abstention recall differs across arms.
**H5c:** Over-refusal rate differs across arms on answerable questions.
**H5d (Directional, zombie knowledge):** On questions whose sole supporting passage has been deleted, compiled arms (B, C) have higher false-positive answer rate than retrieval arms (A, A+) under never-refresh policy. Mechanism: compiled content may persist in the bundle after source deletion.

---

## 2. Metrics (pre-specified primary and secondary)

### Primary (deterministic)

| Metric | Definition | Applies to |
|---|---|---|
| Claim-level correctness | Fraction of required gold claims present in the system answer, averaged over questions | RQ1, RQ2 |
| Stale-answer rate | Fraction of post-change probe questions answered with pre-change information | RQ2 |
| Recovery rate | Fraction of stale probes corrected after one refresh cycle | RQ2 |
| Propagation latency | Wall time (s) from change event to first correct probe answer; p50 and p95 | RQ2 |
| Citation correctness | Fraction of citations that resolve to the cited source passage | RQ1 |
| Fidelity error rate | Claim-level errors in compiled OKF files vs. source passages, per 100 claims | RQ3 |
| Cost per change event | Tokens (input+output), GPU-seconds, wall time, human-minutes (logged exactly) | RQ4 |
| Abstention precision | TP_abstain / (TP_abstain + FP_abstain) | RQ5 |
| Abstention recall | TP_abstain / (TP_abstain + FN_abstain) | RQ5 |
| Over-refusal rate | FP_abstain / all_answerable | RQ5 |

### Secondary (judge-based and retrieval)

| Metric | Definition | Notes |
|---|---|---|
| Faithfulness | Fraction of answer claims supported by cited sources (judge-scored) | Reported with/without judge |
| Unsupported-claim rate | Fraction of answer claims with no citation | Secondary |
| Judge correctness | Judge binary correct/incorrect per answer | Validated on human-annotated subset |
| p50/p95 latency | Query wall time | Logged; not primary |
| Total tokens per query | Input + output tokens | Secondary cost metric |

---

## 3. Statistical Analysis Plan

**All tests are two-sided unless noted above. Holm correction applied to all pairwise tests within each RQ.**

### 3.1 RQ1 and RQ2 — Correctness and stale-answer rate

1. **Omnibus:** Cochran's Q across all arms (paired observations = questions).
2. **Pairwise:** Exact McNemar's test; Holm-adjusted p-values.
3. **Effect size:** Odds ratio from discordant pairs with BCa 95% CI (10,000 bootstrap iterations).
4. **Equivalence:** TOST for each pre-specified pair; SESOI = 10 pp.
5. **Mixed-effects model:** Logistic regression; question as random effect; model family as fixed factor.
6. **Sensitivity:** Repeat primary tests at two additional evidence-token budgets.

### 3.2 RQ2 — Latency and recovery

1. Wilcoxon signed-rank for pairwise latency; Cliff's delta.
2. Kaplan-Meier curves (time-to-reflect per arm and change type); log-rank test for pairwise comparisons.

### 3.3 RQ3 — Fidelity

1. One-sample binomial test: H0: error rate = 0.
2. Raw counts, rate per 100 claims, Wilson 95% CI.
3. Subsample taxonomy agreement: 20% of coded failures, Cohen's kappa.

### 3.4 RQ4 — Cost

1. Mean ± SD and total cost per arm per change event.
2. Break-even N* with BCa CI.
3. Dollar sensitivity analysis (labeled hypothetical; stated list prices).

### 3.5 RQ5 — Abstention

1. McNemar's test for pairwise precision and recall.
2. Zombie-knowledge: Fisher's exact test (one-sided per H5d).

### 3.6 Failure taxonomy

1. Code up to 100 failures per arm (actual count reported).
2. Two-coder agreement on 20% subsample; Cohen's kappa.
3. All cross-tabulations are descriptive (exploratory).

---

## 4. Sample, Splits, and Minimum Detectable Effect

### 4.1 Sample sizes

| Set | Target size | Validation | Purpose |
|---|---|---|---|
| Test | 100–120 items | Fully human-validated (primary annotator); 35-item kappa subset double-annotated by volunteer | Pre-registered evaluation; frozen before any test run |
| Dev | ~60 items | Lightly validated (primary annotator spot-checks LLM-drafted answers) | Retrieval tuning; budget calibration; dry run |
| Change probe set | ~40 changes × 3 probes = ~120 probe instances | Gold answers provided per plan in §4.3 | RQ2 evaluation |
| Unanswerable subset | ~15 items (~13–15% of test) | Fully human-validated | RQ5 evaluation |

> [!NOTE]
> This sample size is **constrained by the annotation budget** (1 primary annotator, ≤10 hours; 1 volunteer, ≤3 hours for the 35-item kappa subset). We report the honest minimum detectable effect and its implication in every paper section discussing statistical power.

### 4.2 Minimum Detectable Effect (honest derivation)

**Setup:**
- n = 110 (midpoint of 100–120)
- C(5,2) = 10 pairwise tests → Holm-adjusted effective alpha ≈ 0.005 (conservative)
- Assumed discordance rate π_d = 0.30 (30% of question pairs show different outcomes across two arms)
- Power target: 80%

**McNemar's test MDE:**
For McNemar's exact test with n_d = n × π_d = 33 discordant pairs, two-sided alpha = 0.005, 80% power:
The MDE (minimum detectable probability of one arm being correct on a discordant pair) is approximately p = 0.75, corresponding to an odds ratio of 3.0, which translates to roughly **10 pp absolute difference in correctness rate** (from base rate 50% to 60% assuming equal marginal rates — conservative).

If the true effect is smaller than 10 pp, this study is underpowered to detect it. This limitation is stated explicitly in Threats to Validity and is the reason we pre-register TOST equivalence at SESOI = 10 pp: a null result at this sample size is informative about the absence of effects ≥ 10 pp, but cannot exclude smaller effects.

**Sensitivity:** A pilot (dev set, n = 60) will produce empirical discordance rates. If π_d < 0.15, we update this analysis and report the revised MDE in `docs/deviations.md` before the test set is queried.

**Power analysis script:** `src/analysis/power_analysis.py` will implement this using `scipy.stats` and `statsmodels`; output is logged to `runs/power/`.

### 4.3 Change-Probe Gold-Answer Plan

Each of the ~40 change events has 3 probe questions: direct, paraphrase, and dependent/multi-hop. Gold answers for probe questions require knowing both the **pre-change** and **post-change** state.

**Gold-answer validation protocol:**

1. **Pre-change gold:** Drafted by LLM from the pinned corpus snapshot; validated by the primary annotator (yes/no: does the answer follow from the pre-change passage?). Time estimate: 2 min per item.
2. **Post-change gold:** Drafted by LLM immediately after the change is applied; validated by the primary annotator against the changed passage. Time estimate: 2 min per item.
3. **Stale classification rule:** An answer is classified as *stale* if it reflects the pre-change gold but not the post-change gold, *correct* if it reflects the post-change gold, *abstain* if the system says it doesn't know, and *other* otherwise. This classification is deterministic (rule-based, not judge-based) where possible; the judge is used only for borderline cases flagged by the annotator.
4. **Annotation time estimate:** 40 changes × 3 probes × (pre + post) × 2 min = **~8 hours** (within the annotation budget when combined with static test items, as the probe set is distinct from the test set).
5. **Contamination check:** Change-probe questions are drafted from the changed passages and checked against the pinned corpus snapshot to confirm they cannot be answered from the pre-change state alone (i.e., they are genuinely freshness-sensitive).

> [!IMPORTANT]
> The change-probe gold answers are part of the benchmark freeze at G3. Their SHA is included in the frozen test-set hash. The annotator must not look at system outputs before completing gold-answer validation.

---

## 5. Annotation Plan

| Annotator | Role | Items | Time estimate |
|---|---|---|---|
| Primary (human, the user) | Full annotation of all test items + probe golds | ~110 test + ~120 probe golds | ~9–10h total |
| Volunteer (1 person) | Double-annotation of 35-item kappa subset (stratified: all unanswerable + multi-hop in the subset, rest random) | 35 test items | ~3h |
| Local LLM (Ollama) | Draft gold claims for all items; primary annotator validates each claim | All items | Automated |

**Inter-annotator agreement:** Cohen's kappa on claim-level correctness (binary: required claim present / absent) on the 35-item kappa subset.
- **Target kappa ≥ 0.70.** If kappa < 0.70: revise guidelines and re-annotate the disagreement items; do not freeze.
- **Kappa between 0.60–0.70:** State as a limitation; do not re-annotate if time budget is exhausted; report with 95% CI.
- **Kappa < 0.60:** Must re-annotate; report as a deviation if the final kappa cannot be raised above 0.60.

---

## 6. Exclusion and Stopping Rules

| Rule | Trigger | Action |
|---|---|---|
| Annotation quality | Kappa < 0.70 on claim-level correctness | Revise guidelines and re-annotate; do not freeze |
| Contamination | A0 correctness > 60% on test items | Flag affected items; report subset analysis excluding high-A0 items |
| Compute shortfall | Cannot complete all arms within weekly quota | Descoping order: B-plain first, then reduce change events 40→30 |
| Run integrity failure | Config hash or git SHA mismatch | Reject run; re-run with correct config |
| MDE drift | Pilot discordance < 15% | Update MDE analysis; record in `docs/deviations.md`; do not alter hypotheses |

---

## 7. What Is Reported Regardless of Outcome

- All pre-registered tests including null and negative results
- All equivalence test results (whether equivalence is established or not)
- The failure taxonomy (even if no dominant failure mode emerges)
- The cost and break-even model (regardless of which arm is cheaper)
- The decision framework (regardless of which arm wins)
- Honest MDE and power limitations stated in Threats to Validity
- Any deviation from this pre-registration is documented in `docs/deviations.md` with reasons

---

## 8. Descoping Order

1. B-plain ablation (zero extra human cost; remove if compute runs out)
2. Domain 2 — not planned (already deferred)
3. Reduce change events: 40 → 30 (drop 2 per change type)
4. Reduce sensitivity sweeps: 3 budget levels → 2
5. **Never cut:** Pre-registration, annotation quality threshold, matched budgets, A0, A+, test-set freeze, systematic literature search

---

## 9. Exploratory Analyses (not pre-registered; labeled in manuscript)

- Effect of question type (factual/procedural/diagnostic/multi-hop/unanswerable) on arm ordering
- Position-in-context effect for RAG arms
- Size-of-change effect on staleness
- OKF lint effectiveness (what fraction of fidelity errors are caught by the linter)
- Dollar cost sensitivity (hypothetical; labeled as such, with stated list prices)
- SESOI sensitivity at 7 pp (see §1)

---

## 10. Venue

Target venue is **not yet decided**. Candidates will be evaluated at G12 by retrieving current calls, page limits, and submission deadlines from official pages. No venue-specific assumptions are built into this pre-registration.

---

## 11. AI-Use Disclosure

The agent prepared all code, scripts, analysis plans, and manuscript draft text. The human is responsible for:
- Verifying the venue's current AI-use policy before submission
- Making any required disclosure in the submitted manuscript
- Verifying all citations (the agent provides `make verify-citations` for assistance)
- All annotation judgments (the agent drafts candidates; the human validates)
- Final submission

---

## 12. Commit Requirement

> This file must be committed to git before any evaluation run. The commit SHA is the pre-registration timestamp. Record it here after committing:

**Pre-registration commit SHA:** `[TO BE FILLED AFTER HUMAN APPROVAL AND COMMIT]`
**Pre-registration date:** `[TO BE FILLED AFTER COMMIT]`
