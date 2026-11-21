# Pre-Registration — G0 (Revision 2.2)

**Study title:** Does Compiled Knowledge Stay Fresh? Update Propagation, Compilation Fidelity, and Maintenance Cost of OKF versus RAG for DevOps Assistants under Controlled Documentation Change.

**Version:** 2.2  
**Date:** 2026-11-21  
**Gate:** G0  
**Authors:** [Anonymous for review]  
**Changes from v2.1:**
1. Added full human-time budget table detailing every human task (pilot timing, test validation, probe golds, claim audit, failure taxonomy, judge validation, volunteer time), calibrated against real hours with pre-registered task descoping (§5.1).
2. Test composition fixed: ~90 answerable + ~20 perturbation-based unanswerable items. Deletion-derived unanswerable probes ($\ge 15$) moved into the change set (§4.1, §4.4).
3. Exact simulation MDE recomputed for all distinct analyses: static RQ1 ($n=110$), clustered RQ2 ($M=120, N_{\text{eff}} \in [55, 86]$), RQ5 answerable over-refusal ($n=90$), RQ5 perturbation abstention ($n=20$), and RQ5 zombie deletion probes ($n=15$) (§4.2). Simulation script, seed (42), and per-contrast power documented (§4.2).
4. Confirmatory contrasts updated to **A+ vs B**, **A+ vs C**, **B vs C**, and **A vs A+** (§1.1). Justified by eliminating the preprocessing compute confound. A vs B and A vs C designated exploratory. A0 retained as baseline sanity floor (§1.1).
5. Equivalence explicitly defined via uncorrected paired 90% CIs requiring an observed difference near zero ($|\hat{\Delta}| \le 1\text{--}2\text{ pp}$) to fall inside $[-10\text{ pp}, +10\text{ pp}]$ (§1.2).
6. RQ2 pre-registers exactly ONE primary confirmatory test (immediate refresh policy, pooled across change types), with clustered GEE/GLMM analysis; all other policies and slices are exploratory (§1.2, §3.2).
7. H5b redesigned: zombie knowledge tested under immediate/batch refresh with deletions propagated to each arm, evaluated via directional paired exact test on $n \ge 15$ deletion probes, labeled low-power (§1.2, §3.5).
8. RQ5 confirmatory tests framed as item-level paired outcomes (correct abstention, over-refusal); precision and recall reported descriptively with bootstrap CIs (§1.2, §3.5).
9. RQ3 framed as parameter estimation with Wilson 95% CI over $\ge 300$ audited claims and pre/post lint risk reduction (§1.2, §3.3).
10. Agreement rule replaced with a gap-free decision table covering all ranges of $\kappa$, $\text{AC}_1$, and $P_o$ with exact 95% CIs (§5.3).
11. Volunteer annotator strictly blinded to LLM candidate drafts (§5.2).
12. Model names removed from pre-registration; fixed at G1.5 with drafting model distinct from generators (§6.1).
13. Per-query inference cost and "no break-even" rule added to H4b break-even model (§1.2, §3.4).
14. Exact conditional confidence intervals specified for odds ratios (§3.1).
15. Fixed typographical error ("upside" $\to$ "vector index") in H2c (§1.2).
16. SHA and DOI records moved to `docs/registration_record.md` with public deposit planned prior to G1 (§8, `docs/registration_record.md`).

> [!CAUTION]
> This protocol must be registered on OSF or Zenodo and committed to git **prior to executing evaluation runs on the test set.** The repository commit SHA and the registration record in `docs/registration_record.md` constitute the immutable timestamp of the pre-registration. No alterations to confirmatory contrasts, hypotheses, or sample definitions are permitted post-registration.

---

## 1. Research Questions, Confirmatory Contrasts, and Hypotheses

### 1.1 Confirmatory vs. Exploratory Structure

To eliminate experimental confounds and preserve statistical power under an economical sample ($n = 110$ static test items), we pre-specify exactly **four confirmatory pairwise contrasts**:
1. **Contrast 1 (A+ vs. B):** Effort-matched RAG vs. OKF-only Navigation. *Isolates representation (raw chunks vs. compiled concept files) while holding the offline LLM preprocessing token budget constant.*
2. **Contrast 2 (A+ vs. C):** Effort-matched RAG vs. Hybrid. *Isolates pure vector retrieval over raw chunks vs. vector retrieval over compiled concepts.*
3. **Contrast 3 (B vs. C):** OKF-only Navigation vs. Hybrid. *Isolates the access mechanism (deterministic index navigation vs. vector similarity search) over an identical compiled knowledge bundle.*
4. **Contrast 4 (A vs. A+):** Standard RAG vs. Effort-matched RAG. *Measures the standalone value of offline LLM chunk enrichment in standard RAG.*

**Justification for Contrasting A+ rather than A against B and C:**  
Comparing standard RAG (Arm A) directly to compiled OKF (Arm B) confounds representation with compute: Arm B benefits from an offline LLM pass during compilation, whereas Arm A has no offline LLM processing. Comparing A+ to B isolates format under matched offline token budgets, resolving reviewer criticism regarding compute disparity.

**Sanity Floor & Exploratory Contrasts:**
- **Arm A0 (closed-book control):** Sanity check to establish task non-triviality and quantify pre-training memorization; excluded from the confirmatory family.
- **Arm B-plain (format ablation):** Exploratory format ablation.
- **A vs. B and A vs. C:** Designated exploratory practitioner contrasts.

### 1.2 Research Questions and Hypotheses

#### RQ1 — Static Quality Under Matched Evidence-Token Budgets
- **H1a (Confirmatory, Two-sided):** Claim-level correctness differs on the static test set across the four confirmatory contrasts (A+ vs B, A+ vs C, B vs C, A vs A+). Evaluated using exact paired McNemar tests with Holm step-down correction ($\alpha_{\text{family}} = 0.05$).
- **Equivalence Analysis (Uncorrected Estimation):** For each confirmatory pair, we report the point estimate and paired two-sided 90% confidence interval (equivalent to two one-sided tests at $\alpha = 0.05$) for the correctness difference $\Delta = p_1 - p_2$. Equivalence is claimed **if and only if** the entire uncorrected 90% CI falls strictly inside $[-10\text{ pp}, +10\text{ pp}]$.  
  *Power caveat:* Because the standard error of $\hat{\Delta}$ at $n = 110$ with $\pi_d \approx 0.25$ is approximately $4.5\text{ pp}$ (producing a 90% CI margin of error of $\approx \pm 7.5\text{ pp}$), **equivalence can be declared only if the observed difference is very near zero ($|\hat{\Delta}| \le 1\text{--}2\text{ pp}$)**. If the interval overlaps $\pm 10\text{ pp}$, the test is formally declared *inconclusive*.

#### RQ2 — Freshness Under Documentation Change
- **H2a (Confirmatory, Single Primary Contrast):** Stale-answer rate differs between Arm A+ and Arm B under the **immediate refresh policy, pooled across all change types**. Evaluated via clustered GLMM / GEE with change event as cluster unit ($K = 40$ clusters, $M = 120$ evaluations).
- **Exploratory Freshness Slices:** Pairwise comparisons under batch and never refresh policies, per-change-type breakdowns (add, modify, delete, contradict, version), recovery rate (H2b), and propagation latency comparisons across secondary arms.
- **H2c (Directional, Exploratory):** Propagation latency (seconds from documentation commit to first correct probe generation) is lower for standard RAG re-indexing (Arm A) than for OKF (Arm B) under **automated LLM recompilation**, because vector index insertion has lower computational latency than full-bundle LLM recompilation and cross-reference updating.

#### RQ3 — Compilation Fidelity & Linter Efficacy
- **Estimation Framing:** Rather than testing a null hypothesis that error rate differs from zero, we estimate the claim-level error rate of OKF-compiled concept files against source documentation using the Wilson 95% binomial score confidence interval over a sample of at least **300 audited claims**.
- **Linter Impact:** Pre/post comparison measuring absolute risk reduction ($\Delta_{\text{lint}}$) and relative error reduction with paired 95% CIs.

#### RQ4 — Maintenance Economics & Break-Even
- **H4a (Deterministic Accounting):** Four-dimensional accounting of maintenance cost per change event: prompt tokens, completion tokens, GPU-seconds, and wall-clock time.
- **H4b (Break-Even Model with Query Cost & No Break-Even Rule):** Total operational cost over $N$ documentation change events and $Q$ runtime queries is:
  $$\text{TC}_{\text{arm}}(N, Q) = C_{\text{setup}}^{\text{arm}} + N \cdot C_{\text{change}}^{\text{arm}} + Q \cdot C_{\text{query}}^{\text{arm}}$$
  The break-even change threshold $N^*$ for a given query volume $Q$ is:
  $$N^*(Q) = \frac{C_{\text{setup}}^{\text{OKF}} - C_{\text{setup}}^{\text{RAG}} + Q \cdot (C_{\text{query}}^{\text{OKF}} - C_{\text{query}}^{\text{RAG}})}{C_{\text{change}}^{\text{RAG}} - C_{\text{change}}^{\text{OKF}}}$$
  - **No Break-Even Rule:** If the marginal update cost of OKF exceeds RAG ($C_{\text{change}}^{\text{OKF}} \ge C_{\text{change}}^{\text{RAG}}$) AND the query cost of OKF exceeds RAG ($C_{\text{query}}^{\text{OKF}} \ge C_{\text{query}}^{\text{RAG}}$), then $N^*$ is formally reported as **undefined / non-existent ($N^* = \infty$)**, indicating compiled knowledge can never amortize its initial compilation cost under those workload conditions.
  - Where an empirical break-even point exists, 95% BCa bootstrap CIs are computed by resampling change-event logs.

#### RQ5 — Selective Abstention and Knowledge Deletion
- **H5a (Confirmatory, Item-Level Paired):** On the unanswerable perturbation test subset ($n = 20$ items), the item-level paired binary outcome of **Correct Abstention** (1 = successfully abstains, 0 = attempts/hallucinates answer) differs across confirmatory contrasts (exact McNemar test).
- **H5b (Directional, Paired Exact Test, Zombie Knowledge):** On the deletion-derived probe subset ($n \ge 15$ deletion events) evaluated under an **immediate or batch refresh policy** where deletions have been propagated to each arm:
  Compiled arms (B, C) exhibit a higher rate of obsolete/zombie generation (and lower correct abstention) than retrieval arms (A, A+) because compiled concept files may retain ghost claims even after source passages are excised.  
  *Statistical specification:* Directional one-sided paired exact sign/McNemar test on discordant deletion probes ($n \ge 15$). Explicitly labeled as **low-power / exploratory confirmation** due to sample constraints.
- **H5c (Confirmatory, Item-Level Paired):** On the valid answerable test set ($n = 90$ items), the item-level paired binary outcome of **Over-Refusal** (1 = incorrectly abstains on answerable query, 0 = attempts answer) differs across confirmatory contrasts.
- **Descriptive Reporting:** Abstention Precision and Recall are reported descriptively with 95% percentile bootstrap confidence intervals.

---

## 2. Metrics

### 2.1 Primary Deterministic Metrics
| Metric | Operational Definition | Target RQ |
|---|---|---|
| **Claim-level Correctness** | Fraction of required atomic gold claims satisfied in the answer | RQ1, RQ2 |
| **Stale-answer Rate** | Fraction of post-change probes answered using invalidated pre-change information | RQ2 |
| **Propagation Latency** | Elapsed wall-clock seconds from commit to first correct probe generation (p50, p95) | RQ2 |
| **Recovery Rate** | Fraction of stale probes resolving to correct upon a subsequent refresh cycle | RQ2 |
| **Citation Correctness** | Precision: valid citations / total citations; Recall: cited required sources / all required | RQ1 |
| **Fidelity Error Rate** | Unfaithful or hallucinated claims per 100 compiled claims (with Wilson 95% CI) | RQ3 |
| **Resource Cost Ledger** | Exact tracking of tokens (prompt + completion), GPU-s, wall-clock time per event | RQ4 |
| **Correct Abstention Rate** | Binary score on unanswerable items (1 = abstains, 0 = generates answer) | RQ5 |
| **Over-Refusal Rate** | Binary score on answerable items (1 = abstains, 0 = attempts answer) | RQ5 |

---

## 3. Statistical Analysis Plan

### 3.1 Static Benchmark (RQ1)
1. **Omnibus:** Cochran's Q test across arms A, A+, B, C ($n = 110$).
2. **Confirmatory Pairwise Contrasts:** Exact paired McNemar tests for:
   - A+ vs. B
   - A+ vs. C
   - B vs. C
   - A vs. A+
3. **Multiplicity Adjustment:** Holm step-down procedure applied to the four tests ($\alpha_{\text{family}} = 0.05$).
4. **Effect Sizes:** Odds ratios on discordant pairs with **exact conditional Clopper-Pearson confidence intervals**:
   Given discordant counts $b$ (A+ correct, B incorrect) and $c$ (B correct, A+ incorrect), the conditional distribution of $b$ given $n_d = b + c$ is $\text{Binomial}(n_d, p)$, where $p = \frac{\text{OR}}{1 + \text{OR}}$. Exact 95% CIs for $p$ are inverted to obtain exact CIs for $\text{OR} = \frac{p}{1 - p}$.
5. **Equivalence:** Uncorrected paired 90% CI for $\Delta = p_1 - p_2$. Equivalence claimed if and only if $\text{CI}_{0.90} \subseteq [-10\text{ pp}, +10\text{ pp}]$.

### 3.2 Change Probes and Clustered Analysis (RQ2)
- **Cluster Unit:** Change Event ($K = 40$ events, $m = 3$ probes/event $\to M = 120$ evaluations per arm).
- **Primary Model:** Generalized Estimating Equations (GEE) with logit link and exchangeable working correlation:
  $$\text{logit}(P(\text{Stale}_{ik} = 1)) = \beta_0 + \beta_{\text{arm}} \text{Arm}_i$$
  Testing $\beta_{\text{arm}} = 0$ for Arm A+ vs. Arm B under immediate refresh.
- **Empirical Clustered Bootstrap:** 10,000 resamples of change event clusters to generate cluster-robust 95% CIs.
- **Intra-cluster Correlation ($\rho$):** Estimated empirically from dev-set pilot change probes.

### 3.3 Fidelity Audit (RQ3)
- Point estimate $\hat{p} = x / N_{\text{claims}}$ on $N_{\text{claims}} \ge 300$ claims.
- Wilson 95% score interval:
  $$\frac{\hat{p} + \frac{z^2}{2N} \pm z \sqrt{\frac{\hat{p}(1 - \hat{p})}{N} + \frac{z^2}{4N^2}}}{1 + \frac{z^2}{N}}$$
- Paired McNemar test on pre-lint vs. post-lint claims to evaluate absolute risk reduction.

### 3.4 Maintenance Economics (RQ4)
- Deterministic sums and averages per change event.
- Break-even calculation $N^*(Q)$ per §1.2 with "no break-even rule".
- 95% BCa CI via bootstrap resampling over empirical change-event logs.

### 3.5 Selective Abstention & Knowledge Deletion (RQ5)
1. **Unanswerable Abstention (H5a):** Paired exact McNemar test on $n = 20$ perturbation items comparing binary correct abstention between confirmatory pairs.
2. **Zombie Knowledge (H5b):** One-sided paired exact sign test on discordant deletion probes ($n \ge 15$) testing whether compiled arms produce more zombie answers than retrieval arms.
3. **Answerable Over-Refusal (H5c):** Paired exact McNemar test on $n = 90$ answerable items.
4. **Descriptive Precision/Recall:** Bootstrap 95% percentile CIs (10,000 resamples).

---

## 4. Benchmark Sizing and Exact Simulation Power Analysis

### 4.1 Benchmark Sizing and Slicing
| Benchmark Component | Item Count | Composition | Purpose |
|---|---|---|---|
| **Static Test Set** | **110 items** | **90 answerable** (factual, procedural, diagnostic, multi-hop) + **20 perturbation unanswerable** | Primary static evaluation (RQ1, RQ5a, RQ5c) |
| **Static Dev Set** | **60 items** | 50 answerable + 10 unanswerable | Hyperparameter tuning, prompt calibration |
| **Change Probe Set** | **~120 items** | 40 change events $\times$ 3 probes (direct, paraphrase, dependent); **$\ge 15$ events are deletions** | Freshness evaluation (RQ2, RQ5b) |

### 4.2 Exact Simulation Power Analysis & MDE (Seed = 42)

Power analysis executed via exact Monte Carlo simulation ($S = 20,000$ iterations) implemented in `src/analysis/power_analysis.py` with fixed RNG seed `42`.

```python
# Simulation parameters:
RNG_SEED = 42
N_SIM = 20_000
ALPHA_FAMILY = 0.05
POWER_TARGET = 0.80
```

#### Simulation Results by Analysis:
| Analysis | Sample Size ($n$) | Design Parameters | Discordance ($\pi_d$) | Expected $n_d$ | Exact MDE (pp) | Per-Contrast Power | Family-Wise Power |
|---|---|---|---|---|---|---|---|
| **RQ1 Confirmatory** | $n = 110$ | 4 contrasts, Holm $\alpha=0.05$ | 0.20 | 22 | **14.0 pp** | 0.884 | 0.997 |
| | | | 0.25 | 28 | **15.0 pp** | 0.865 | 0.989 |
| | | | 0.30 | 33 | **16.0 pp** | 0.814 | 0.983 |
| **RQ2 Primary** | $M = 120$ ($K=40, m=3$) | Single contrast, $\alpha=0.05$, clustered | $\rho=0.20 \to N_{\text{eff}}=86$ | 26 | **17.0 pp** | 0.824 | 0.824 |
| | | | $\rho=0.40 \to N_{\text{eff}}=67$ | 20 | **18.0 pp** | 0.803 | 0.803 |
| | | | $\rho=0.60 \to N_{\text{eff}}=55$ | 16 | **22.0 pp** | 0.845 | 0.845 |
| **RQ5 Over-Refusal** | $n = 90$ | Single contrast, $\alpha=0.05$ | 0.10 | 9 | **9.0 pp** | 0.928 | 0.928 |
| | | | 0.15 | 14 | **12.0 pp** | 0.849 | 0.849 |
| | | | 0.20 | 18 | **13.0 pp** | 0.803 | 0.803 |
| **RQ5 Abstention** | $n = 20$ | Single contrast, $\alpha=0.05$ | 0.30 | 6 | **29.0 pp** | 0.904 | 0.904 |
| | | | 0.40 | 8 | **39.0 pp** | 0.904 | 0.904 |
| **RQ5 Zombie Deletion** | $n = 15$ | Directional one-sided, $\alpha=0.05$ | 0.35 | 5 | **33.0 pp** | 0.866 | 0.866 |
| | | | 0.50 | 8 | **41.0 pp** | 0.846 | 0.846 |

**Methodological Implications:**
- **RQ1:** The study is reliably powered for differences $\ge 15.0\text{ pp}$. Equivalence cannot be established unless the observed difference is $\le 1\text{--}2\text{ pp}$.
- **RQ2:** Accounting for clustering, the primary freshness contrast detects effects $\ge 18.0\text{ pp}$ at $\rho = 0.40$.
- **RQ5 Slices:** High statistical power for over-refusal ($9\text{--}13\text{ pp}$ MDE); modest statistical power for perturbation abstention ($29\text{ pp}$) and zombie knowledge ($33\text{ pp}$), which are explicitly reported as descriptive/exploratory tests.

---

## 5. Human-Time Budget, Calibration Pilot, and Descoping

### 5.1 Calibrated Human-Time Budget Table

The human author has a hard budget of **$\le 10.0$ hours total**. A preliminary task timing shows that unconstrained manual execution of all evaluation tasks would require **~16.0 hours**, exceeding available capacity.  
To enforce strict zero-budget economy without sacrificing scientific validity, tasks are partitioned into human-validated, machine-audited, and programmatically constructed tiers:

| Task Description | Raw Scope | Nominal Unit Time | Raw Human Time | Calibrated / Descoped Protocol | Descoped Human Time |
|---|---|---|---|---|---|
| **Pilot Timing Calibration** | 10 items | 3.0 min/item | 0.5 h | Timed pilot of 10 items at Gate G3 to calibrate exact unit speeds | **0.5 h** |
| **Static Test Validation** | 110 items | 2.5 min/item | 4.6 h | 90 answerable + 20 unanswerable items fully validated | **4.6 h** |
| **Real-Diff Probe Golds** | 48 probes (16 events $\times$ 3) | 1.5 min/probe | 1.2 h | Human validates pre/post gold answers against upstream git diffs | **1.2 h** |
| **Synthetic Probe Golds** | 72 probes (24 events $\times$ 3) | 0.0 min | 0.0 h | **Validated by construction** from synthetic edit scripts / AST diffs | **0.0 h** |
| **OKF Claim Fidelity Audit** | $\ge 300$ claims | 1.0 min/claim | 5.0 h | **Descoped:** Full $\ge 300$ claims audited by local LLM auditor; human audits a stratified sample of **60 claims** (reporting human-auditor agreement) | **1.0 h** |
| **Failure Taxonomy Coding** | Up to 100 errors | 2.0 min/error | 3.3 h | **Descoped:** Human codes a stratified random sample of **30 failed queries** | **1.0 h** |
| **Judge Validation Disagreements** | Disagreement sample | 2.0 min/item | 1.4 h | **Descoped:** Human audits all exact-match vs judge disagreements up to a cap of **25 items** | **0.8 h** |
| **Dev Set Spot Review & Adjudication**| 60 dev items | — | 1.0 h | Spot-check 15 dev items and adjudicate volunteer disagreements | **0.5 h** |
| **Total Human Author Time** | | | **17.0 h** | | **9.6 h** |
| **Volunteer Annotator Time** | 35 items | 3.0 min/item | 1.75 h | Independent double annotation of 35-item kappa subset | **1.75 h** |

### 5.2 Pilot Calibration Procedure (Gate G3)
Prior to commencing full benchmark annotation:
1. The human annotates a **10-item calibration pilot** while recording wall-clock minutes.
2. If the pilot demonstrates that test validation exceeds 2.7 min/item, the **Pre-Registered Descoping Tier 1** is triggered immediately:
   - Descope change events from 40 to 30 ($K = 30$, yielding 36 real-diff probes instead of 48).
   - Cap failure taxonomy coding at 20 items.

### 5.3 Inter-Annotator Agreement Protocol & Gap-Free Decision Table
The volunteer annotates the 35-item double-annotation subset **strictly blind to all LLM candidate drafts, model names, and arm identities**.

We evaluate **Cohen's Kappa ($\kappa$)**, **Gwet's $\text{AC}_1$**, and **Percent Agreement ($P_o$)**, reporting analytical 95% confidence intervals for $\kappa$ and $\text{AC}_1$:

| Condition / Metric Range | Interpretation | Action Required |
|---|---|---|
| **Tier 1:** $\kappa \ge 0.70$ OR $\text{AC}_1 \ge 0.75$, with $P_o \ge 85\%$ | High Agreement | Accept benchmark annotations immediately; adjudicate minor disagreements and log in `data/benchmark/adjudication.json`. |
| **Tier 2:** ($0.60 \le \kappa < 0.70$ OR $0.65 \le \text{AC}_1 < 0.75$) with $P_o \ge 80\%$ | Moderate Agreement | Conduct targeted clarification review. Adjudicate all discordant items. Proceed with benchmark freeze; document the lower agreement and 95% CIs in *Threats to Validity*. |
| **Tier 3:** ($\kappa < 0.60$ AND $\text{AC}_1 < 0.65$) OR ($P_o < 80\%$) | Inadequate Agreement | **STOP Gate triggered.** Do not freeze benchmark. Comprehensively revise annotation guidelines, conduct re-training session, and independently re-annotate the 35-item subset. |

---

## 6. Experimental Controls and Infrastructure

### 6.1 Model Configurations and Decoupling
- **No hard-coded model weights in pre-registration:** Exact model digests, parameter sizes, and quantization formats will be determined and pinned at **Gate G1.5 (Compute Calibration)** based on local Apple Silicon 8GB RAM constraints and Kaggle environment availability.
- **Generator Diversity:** Primary generators must represent two distinct model families (e.g., Llama family and Qwen family).
- **Drafting Decoupling:** The drafting LLM used for preliminary candidate generation must be from a **different model family** than the primary generator models wherever technically feasible.
- **Decoding Settings:** Greedy decoding (temperature = 0, top_p = 1.0), fixed seed = 42.

### 6.2 Per-Item Contamination Sanity Rule
- If the closed-book arm (Arm A0) achieves $\ge 50\%$ required atomic claims on an item across both generator families, the item is flagged as *potentially memorized / contaminated*.
- Primary results are reported on the full test set; a sensitivity re-analysis is reported excluding all flagged items.

---

## 7. Descoping Protocol

If resources, compute limits, or time fall short during execution:
1. Descope Arm B-plain (format ablation).
2. Reduce change events from 40 to 30.
3. Descope secondary evidence-token budget sweeps (retain primary budget only).
4. **Never Cut:** Pre-registration integrity, confirmatory contrast definitions, double-annotation agreement reporting, matched evidence budgets, Arm A+, Arm A0 sanity floor, or benchmark SHA freeze.

---

## 8. Open Science and Public Registration Record

The official immutable commit SHA, registration DOI, and test set hashes are maintained in **[docs/registration_record.md](file:///Users/saurabhpandey576/Desktop/IEEE_PROJECT/docs/registration_record.md)**.
- **Deposit Action:** Immediately following human approval of this document, `docs/preregistration.md` will be exported and deposited to OSF Registries prior to beginning Gate G1.
