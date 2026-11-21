# Pre-Registration — G0 (Revision 2.1)

**Study title:** Does Compiled Knowledge Stay Fresh? Update Propagation, Compilation Fidelity, and Maintenance Cost of OKF versus RAG for DevOps Assistants under Controlled Documentation Change.

**Version:** 2.1  
**Date:** 2026-11-21  
**Gate:** G0  
**Authors:** [Anonymous for review]  
**Changes from v2.0:** Exact simulation MDE numbers inserted (§4.2); 4 confirmatory contrasts defined (A vs B, A vs C, B vs C, A vs A+) with A0 as sanity check and all others exploratory (§1, §3.1); equivalence claims replaced with parameter estimation and two-sided 90% (paired TOST-equivalent) CIs requiring the full interval inside the ±10 pp margin (§1); 7 pp sensitivity removed; change-probe clustered analysis (change event as random cluster effect / cluster bootstrap) with effective sample size stated (§3.2, §4.3); annotation hours recalculated with synthetic changes validated by construction and human hand-validation focused on real-diff changes (§4.3, §5); unanswerable items increased to ≥30 items using deletion- and perturbation-derived queries (§4.1, §4.4); RQ3 framed as parameter estimation (Wilson 95% CI on claim error rate, before/after lint comparison) with minimum audited claim threshold (§1, §3.3); agreement metrics harmonized with percent agreement and Gwet's AC1 alongside Cohen's kappa (§5, §6); volunteer annotation protocol made strictly blind to LLM candidate drafts with drafting model recorded (§5); contamination rule formalized at per-item level (§6); H2c reworded for automated recompilation (§1); and formal OSF / Zenodo pre-registration deposit plan added (§12).

> [!CAUTION]
> This document must be registered on OSF or Zenodo and committed to git **before any evaluation script is run on the test set.** The repository commit SHA and the registration DOI/URL constitute the immutable timestamp of the pre-registration. No alterations to hypotheses, confirmatory contrasts, metrics, or statistical procedures are permitted after test-set evaluation commences. Any subsequent analytical variation must be documented as an exploratory deviation in `docs/deviations.md`.

---

## 1. Research Questions, Hypotheses, and Confirmatory Contrasts

### 1.1 Confirmatory vs. Exploratory Structure

To control family-wise type I error without sacrificing statistical power on an economical sample ($n \approx 110$ test questions), we strictly pre-specify exactly **four confirmatory pairwise contrasts** for primary static and freshness comparisons:
1. **Contrast 1:** Arm A (standard RAG) vs. Arm B (OKF-only navigation)
2. **Contrast 2:** Arm A (standard RAG) vs. Arm C (Hybrid RAG over OKF)
3. **Contrast 3:** Arm B (OKF-only navigation) vs. Arm C (Hybrid RAG over OKF)
4. **Contrast 4:** Arm A (standard RAG) vs. Arm A+ (effort-matched RAG)

All four confirmatory contrasts are evaluated using exact paired McNemar tests with Holm step-down correction ($\alpha_{\text{family}} = 0.05$).  
- **Arm A0 (closed-book control)** is strictly a **sanity check / baseline floor** to verify task non-triviality and test for pre-training contamination; it is excluded from the confirmatory testing family.  
- **Arm B-plain (format ablation)** and any other pairwise comparisons (e.g., A+ vs B, A+ vs C) are designated **exploratory**.

### 1.2 Research Questions and Hypotheses

#### RQ1 — Static Quality Under Matched Evidence-Token Budgets
- **H1a (Confirmatory, Two-sided):** Claim-level correctness differs on the static test set for the four confirmatory contrasts (A vs B, A vs C, B vs C, A vs A+). Tested via exact McNemar with Holm correction ($\alpha = 0.05$).
- **RQ1 Equivalence Analysis (Estimation-based):** For each confirmatory pair, we report the point estimate and paired two-sided 90% confidence interval (equivalent to two one-sided tests at $\alpha = 0.05$) for the difference in correctness ($\Delta = \text{Rate}_1 - \text{Rate}_2$). Equivalence is declared **if and only if** the entire 90% confidence interval falls strictly within the pre-specified equivalence margin of $[-10\text{ pp}, +10\text{ pp}]$.  
  *Power caveat:* At $n \approx 110$, statistical power to demonstrate equivalence within $\pm 10$ pp is modest; it is attainable only when the observed difference is very near zero and for uncorrected or large contrasts. If the confidence interval overlaps the boundary, the outcome is formally reported as *inconclusive with respect to equivalence*.

#### RQ2 — Freshness After Typed Changes Under Refresh Policies
- **H2a (Confirmatory, Two-sided):** Stale-answer rate on change-sensitive probes differs across the confirmatory contrasts under immediate, batch, and never refresh policies.
- **H2b (Exploratory):** Recovery rate (fraction of stale probes corrected upon subsequent refresh) across arms.
- **H2c (Directional):** Propagation latency (wall-clock time from change trigger to first correct probe generation) is lower for standard RAG (Arm A re-indexing) than for OKF (Arm B) under **automated LLM recompilation**, because vector embedding and upside index insertion have lower computational latency than full-bundle LLM recompilation and cross-reference updating.
- **RQ2 Equivalence Analysis:** Point estimate and 90% CI for stale-answer rate difference; equivalence declared only if the CI falls strictly within $[-10\text{ pp}, +10\text{ pp}]$.

#### RQ3 — Compilation Fidelity & Linter Efficacy
Rather than testing a trivial null hypothesis that "error rate differs from zero", RQ3 is framed as **rigorous parameter estimation**:
- **Estimation:** Measure the claim-level error rate of OKF-compiled concept files against source documentation passages using the Wilson 95% binomial score confidence interval over a minimum audited sample of at least **300 extracted atomic claims**.
- **Linter Impact:** Measure the claim-level error rate before and after automated OKF linting (broken link elimination, orphan concept detection, sourceless claim pruning, contradiction checks), estimating the absolute risk reduction ($\Delta_{\text{lint}}$) and relative risk reduction with paired 95% CIs.

#### RQ4 — Maintenance Economics
- **H4a (Descriptive / Measurement):** Cost per change event measured deterministically across four resource dimensions: input/output tokens, GPU-seconds, wall-clock time, and human-minutes. No stochastic hypothesis test; all numbers are audited from run logs.
- **H4b (Break-even Model):** Analytical calculation of the intersection point $N^*$ (cumulative changes where compiled maintenance cost equals cumulative retrieval cost), with 95% BCa bootstrap confidence intervals derived by resampling change events.

#### RQ5 — Selective Abstention and Knowledge Deletion
- **H5a (Confirmatory):** Abstention precision and recall on the unanswerable question set ($\ge 30$ items) differ across the confirmatory arm contrasts.
- **H5b (Directional, Zombie Knowledge):** On questions where supporting source documentation was deleted, compiled arms (B, C) exhibit a significantly higher rate of obsolete / hallucinated generation (and lower abstention) than retrieval arms (A, A+) under the never-refresh policy (evaluated via one-sided Fisher's exact test).

---

## 2. Metrics

### 2.1 Primary Deterministic Metrics
| Metric | Operational Definition | Target RQ |
|---|---|---|
| **Claim-level Correctness** | Fraction of pre-defined required gold claims present in the answer, averaged across items | RQ1, RQ2 |
| **Stale-answer Rate** | Fraction of post-change probe queries answered using invalidated pre-change information | RQ2 |
| **Propagation Latency** | Elapsed seconds from documentation commit to first correct answer generation (p50, p95) | RQ2 |
| **Recovery Rate** | Fraction of stale probes resolving to correct upon a single batch/scheduled refresh cycle | RQ2 |
| **Citation Precision / Recall** | Fraction of generated citations matching gold source passage IDs; fraction of required sources cited | RQ1 |
| **Claim Fidelity Error Rate** | Number of unfaithful or hallucinated claims per 100 compiled claims (with Wilson 95% CI) | RQ3 |
| **Cost Ledger** | Explicit accounting of tokens (prompt + completion), GPU-s, wall time, human-min per event | RQ4 |
| **Abstention Precision & Recall** | Precision: $\frac{\text{True Abstentions}}{\text{Total Abstentions}}$; Recall: $\frac{\text{True Abstentions}}{\text{Total Unanswerable}}$ | RQ5 |
| **Over-refusal Rate** | Fraction of valid, answerable questions where the system incorrectly abstains | RQ5 |

### 2.2 Secondary & Diagnostic Metrics
- **Judge Agreement Rate:** Binary correctness scored by local secondary LLM judge, validated against human gold.
- **Faithfulness Score:** Fraction of answer statements grounded directly in retrieved or navigated context.
- **Tokens per Query:** Inference-time token consumption across arms.

---

## 3. Statistical Analysis Plan

### 3.1 Static Benchmark (RQ1)
1. **Omnibus Test:** Cochran's Q across all four experimental arms (A, A+, B, C) on the paired test items.
2. **Confirmatory Pairwise Contrasts:** Four exact McNemar tests on paired discordance counts:
   - Contrast 1: A vs. B
   - Contrast 2: A vs. C
   - Contrast 3: B vs. C
   - Contrast 4: A vs. A+
3. **Multiplicity Correction:** Holm step-down procedure applied to the four confirmatory tests to enforce family-wise $\alpha = 0.05$.
4. **Effect Sizes:** Odds ratios on discordant pairs ($b/c$) with 95% BCa bootstrap confidence intervals (10,000 resamples).
5. **Equivalence Bounds:** Paired 90% confidence intervals for $\Delta = p_1 - p_2$. Equivalence claimed if and only if $\text{CI}_{0.90} \subseteq [-10\text{ pp}, +10\text{ pp}]$.
6. **Exploratory Modeling:** Mixed-effects logistic regression:
   $$\text{logit}(P(Y_{ij} = 1)) = \beta_0 + \beta_{\text{arm}} \text{Arm}_i + u_j, \quad u_j \sim \mathcal{N}(0, \sigma_u^2)$$
   where $u_j$ is the random effect for question $j$.

### 3.2 Change Probes and Clustered Analysis (RQ2)
Because probe questions are grouped around change events (3 probe questions per change event: direct, paraphrase, dependent/multi-hop), individual probe responses are statistically clustered.
- **Clustered Unit:** The **Change Event** is the cluster unit.
- **Effective Sample Size:** With $K \approx 40$ change events and $m = 3$ probes per cluster ($M = 120$ total probe evaluations per arm), the effective sample size is:
  $$N_{\text{eff}} = \frac{K \cdot m}{1 + (m - 1)\rho}$$
  Assuming an intra-cluster correlation $\rho \approx 0.40$ across probes of the same documentation change, $N_{\text{eff}} \approx \frac{120}{1 + (2)(0.40)} = \frac{120}{1.8} \approx 67$ independent observations.
- **Estimation & Testing:**
  - Generalized Estimating Equations (GEE) with exchangeable working correlation or Generalized Linear Mixed Models (GLMM) with a random intercept for change event:
    $$\text{logit}(P(\text{Stale}_{ik} = 1)) = \gamma_0 + \gamma_{\text{arm}} \text{Arm}_i + v_k, \quad v_k \sim \mathcal{N}(0, \sigma_v^2)$$
  - Cluster bootstrap (resampling entire change event clusters with replacement, 10,000 iterations) to construct 95% CIs for stale-answer rates and recovery rates.
  - Survival / Latency: Kaplan-Meier curves for time-to-reflect, clustered log-rank test across arms.

### 3.3 Fidelity Audit (RQ3)
- Sample $\ge 300$ atomic claims randomly stratified across compiled OKF concept files.
- Compute raw error count $x$ and audit sample $N_{\text{claims}}$.
- Report point estimate $\hat{p} = x / N_{\text{claims}}$ and Wilson 95% score interval.
- Paired comparison of pre-lint vs. post-lint claims to calculate absolute error reduction with 95% CI.

### 3.4 Economic Ledger & Break-Even (RQ4)
- Deterministic sums and averages per change event.
- Break-even point $N^*$ modeled as:
  $$N^* = \frac{\text{Initial Compilation Cost}_{\text{OKF}} - \text{Initial Indexing Cost}_{\text{RAG}}}{\text{Marginal Cost per Change}_{\text{RAG}} - \text{Marginal Cost per Change}_{\text{OKF}}}$$
- 95% BCa CI for $N^*$ via bootstrap resampling over the 40 empirical change-event cost logs.

---

## 4. Benchmark Sizing, Exact Simulation MDE, and Change-Probe Design

### 4.1 Benchmark Sizing
| Split | Item Count | Composition | Validation Standard |
|---|---|---|---|
| **Test Set** | **110 items** (range: 100–120) | ~25 factual, ~25 procedural, ~20 diagnostic, ~15 multi-hop, **$\ge 30$ unanswerable** | 100% human-validated by Primary Annotator; 35-item subset double-annotated blind by Volunteer |
| **Dev Set** | **60 items** | Proportional mix across DevOps topics | LLM-drafted; spot-checked and calibrated by Primary Annotator |
| **Change Probes** | **~120 items** (40 events $\times$ 3 probes) | Direct, paraphrase, dependent/multi-hop | Synthetic changes: gold by construction; Real-diff changes: hand-validated |

### 4.2 Exact Simulation Power Analysis & MDE

The exact simulation script (`src/analysis/power_analysis.py`) simulates $S = 20,000$ synthetic test runs evaluating $m = 4$ confirmatory McNemar contrasts with exact binomial p-values and Holm step-down correction at family-wise $\alpha = 0.05$, aiming for $80\%$ per-contrast power.

#### Simulation Results ($n = 110$ paired items):
| Discordance Rate ($\pi_d$) | Expected Discordant Pairs ($n_d$) | Exact MDE (pp) | Per-Contrast Power at MDE | Family-Wise Power |
|---|---|---|---|---|
| **0.15** | 16 | **12.0 pp** | 0.915 | 0.998 |
| **0.20** | 22 | **14.0 pp** | 0.883 | 0.997 |
| **0.25** | 28 | **16.0 pp** | 0.927 | 0.997 |
| **0.30** | 33 | **16.0 pp** | 0.817 | 0.985 |
| **0.35** | 38 | **18.0 pp** | 0.847 | 0.991 |

*(Sensitivity across sample sizes: at $n=100$, MDE is $12.0\text{--}20.0$ pp; at $n=120$, MDE is $12.0\text{--}18.0$ pp).*

**Interpretation & Methodological Honesty:**
With $n = 110$, the honest minimum detectable effect for confirmatory contrasts is **14.0 to 16.0 percentage points** under realistic discordance rates ($\pi_d \in [0.20, 0.30]$). Effects smaller than 14 pp cannot be reliably distinguished from chance under family-wise error control. This reality is explicitly documented in the manuscript's *Threats to Validity*. Equivalence cannot be confirmed unless the confidence interval is narrower than $\pm 10$ pp, which requires discordance to be small or observed differences to be near zero.

### 4.3 Change-Probe Gold Answer Plan & Economical Annotation
To strictly respect the human time budget ($\le 10$ hours), change-probe golds are partitioned:
1. **Synthetic Changes (~24 events, 72 probes):** Generated programmatically via deterministic edit scripts (e.g., parameter renames, CLI flag deprecations, port reassignments, config key migrations). **Gold pre- and post-answers are established by construction directly from the generator script AST/diff rules.** Human verification overhead is 0 hours.
2. **Real-Diff Changes (~16 events, 48 probes):** Derived from actual upstream documentation release commits (Kubernetes, Docker). Pre- and post-change gold claims are drafted by LLM and hand-validated by the primary annotator against upstream git diffs.
3. **Time Calculation:**
   - 48 real-diff probe golds $\times$ 2 minutes = **1.6 hours**
   - 110 static test questions $\times$ 3 minutes = **5.5 hours**
   - Spot review of dev set (60 items) = **1.0 hour**
   - Adjudication and oversight = **1.0 hour**
   - **Total Human Annotation Time:** **~9.1 hours** (strictly within $\le 10$ hour limit).

### 4.4 Unanswerable & Zombie Knowledge Subset ($\ge 30$ items)
To test RQ5 robustly:
- **Deletion-derived ($n \ge 15$):** Questions whose sole ground-truth source passage in the initial snapshot is completely excised during a documentation deletion event.
- **Perturbation / Out-of-Scope ($n \ge 15$):** Questions with false premises, fictitious flags, or features belonging to non-existent tool versions (e.g., asking for Kubernetes v1.34-specific deprecations when snapshot is v1.30).

---

## 5. Human Annotation Protocol and Inter-Annotator Agreement

### 5.1 Annotator Roles and Blinding
- **Primary Annotator (Human Author):** Validates all 110 test items and the 48 real-diff change probes.
- **Volunteer Annotator (Independent Human):** Double-annotates a stratified subset of **35 test items** (including $\ge 10$ unanswerable, $\ge 8$ multi-hop, and the remainder random factual/procedural).
- **Blinding Protocol:** The volunteer annotator is provided **only** with the question, the source documentation passage, and the annotation guidelines. The volunteer is **strictly blinded to all LLM candidate drafts, model names, and arm outputs**.
- **Drafting Provenance:** Any preliminary draft claims provided to the primary annotator are generated by a pinned local model (`Qwen2.5-Coder-7B-Instruct` or `Llama-3.2-3B-Instruct`), and the exact model family and digest are logged.

### 5.2 Agreement Metrics & Standards
Because Cohen's kappa is known to suffer from the "prevalence paradox" on high-agreement skewed datasets, we report three complementary agreement metrics on the 35-item double-annotated subset:
1. **Percent Agreement ($P_o$):** Raw proportion of agreed binary judgments.
2. **Cohen's Kappa ($\kappa$):** Standard chance-corrected metric.
3. **Gwet's $\text{AC}_1$:** Paradox-resistant agreement coefficient for binary classification.

**Thresholds and Action Rules:**
- **Standard:** Target is **$\kappa \ge 0.70$** OR **Gwet's $\text{AC}_1 \ge 0.75$** with **Percent Agreement $P_o \ge 85\%$**.
- **If $\kappa \ge 0.70$ (or $\text{AC}_1 \ge 0.75$):** Agreement is validated. Primary annotations are accepted; disagreements are adjudicated and logged in `data/benchmark/adjudication.json`.
- **If $\kappa \in [0.60, 0.70)$ and $\text{AC}_1 < 0.75$:** A targeted guideline clarification session is conducted. Disagreements are adjudicated. The lower agreement and its 95% CI are explicitly reported in the paper as a construct validity limitation.
- **If $\kappa < 0.60$ and $\text{AC}_1 < 0.65$:** **STOP Gate triggered.** Annotation guidelines must be comprehensively revised, and the 35 items must be independently re-annotated before benchmark freezing.

---

## 6. Experimental Controls and Exclusion Rules

### 6.1 Controls Across All Arms
- **Prompt Parity:** Exact identical system prompt and instruction skeleton across all arms; only the evidence context injection differs.
- **Decoding Settings:** Greedy decoding (temperature = 0, top_p = 1.0), fixed seed = 42. Pinned open-weight model digests.
- **Budget Matching:** Matched evidence-token budget per question ($\pm 10\%$). Any index-navigation tokens consumed by Arm B count directly against its evidence budget.
- **Effort-Matched RAG (Arm A+):** Preprocessing LLM token budget for chunk enrichment is matched exactly to the token budget consumed during OKF bundle compilation.

### 6.2 Exclusion and Stopping Rules
1. **Contamination Sanity Rule (Item-level):** If the closed-book arm (Arm A0) correctly answers an item with detailed version-specific precision, the item is checked against pre-training cutoff. If $\ge 50\%$ of required atomic claims are answered by A0 across both generator families, the item is flagged. Primary analysis is reported on the full test set, accompanied by a sensitivity re-analysis excluding flagged items.
2. **Benchmark Freeze:** SHA-256 hash of the finalized, adjudicated test set file (`data/benchmark/test_gold.json`) is computed, logged in `docs/STATE.md`, and committed before running any test query.
3. **Run Integrity:** Any run missing model digest, config hash, or git SHA in its run log is invalidated and re-executed.

---

## 7. Descoping Protocol

If compute, memory, or time resources fall short:
1. Descope Arm B-plain (format ablation).
2. Reduce change events from 40 to 30 (preserving proportional change-type balance).
3. Reduce secondary evidence-token budget sweeps (retain primary pre-registered budget only).
4. **Never Cut:** Pre-registration integrity, confirmatory contrast definitions, double-annotation agreement reporting, matched evidence budgets, Arm A+, Arm A0 sanity check, or benchmark SHA freeze.

---

## 8. Open Science, OSF / Zenodo Registration Plan

To guarantee reviewer-hardened empirical integrity:
1. Prior to issuing any test queries (at Gate G3 freeze), this document (`docs/preregistration.md`) will be exported to PDF and registered on the **Open Science Framework (OSF)** or deposited as an immutable timestamped preprint/artifact on **Zenodo**.
2. The public registration URL / DOI and the exact git commit SHA will be recorded in Section 9 below and cited in the submitted manuscript.

---

## 9. Immutable Registration Record

- **Git Commit SHA:** `[RECORDED IMMEDIATELY UPON COMMIT]`
- **OSF / Zenodo DOI/URL:** `[RECORDED PRIOR TO TEST EVALUATION AT G3]`
- **Registration Timestamp:** `2026-11-21`
- **Benchmark Test File Hash (SHA-256):** `[FROZEN AT G3]`
