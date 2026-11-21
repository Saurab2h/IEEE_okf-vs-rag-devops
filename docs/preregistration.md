# Pre-Registration — G0 (Revision 2.6)

**Study title:** Does Compiled Knowledge Stay Fresh? Update Propagation, Compilation Fidelity, and Maintenance Cost of OKF versus RAG for DevOps Assistants under Controlled Documentation Change.

**Version:** 2.6  
**Date:** 2026-11-21  
**Gate:** G0  
**Authors:** [Anonymous for review]  
**Changes from v2.5:**
1. **RQ5b Unit of Analysis & Deletion Count Reconciled:** The deletion event ($n = 15$ events: 4 real-diff, 11 synthetic) is established as the unit of analysis for RQ5b. Count reconciled across §1.2, §3.5, §4.1, and §4.3; the historical "$\ge 7$ extra deletion probes" text is removed entirely (§1.2, §3.5, §4.1, §4.3).
2. **Simulation Script & Power Table Updated:** `src/analysis/power_analysis.py` updated to resolve small-$n$ line formatting and save script SHA-256 hash (`102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0`) in `runs/power/power_results.json`. The exact terminal output is pasted into §4.2. Headline power is reported at the strictest Holm threshold ($\alpha_1 = 0.0125$), with unadjusted nominal power ($\alpha = 0.05$) shown as best-case. RQ2 power is explicitly labeled as approximate (§4.2).
3. **Hours Cap & Floor Override Governance:** Re-worded the 10.0-hour cap so that the 70-item floor (30 natural + 40 programmatic items) can override the cap if empirical pilot speed $\mu_{\text{unit}}$ is severely delayed, requiring time overages to be logged in `docs/deviations.md` and disclosed in the manuscript (§5.1, §5.2).
4. **Programmatic Spot-Check Failure Rule & Generator Unit Tests:** Pre-registered a zero-tolerance failure rule (1 error in spot-check triggers batch rejection, debugging, and regeneration) and mandated automated unit tests for all synthetic item generator scripts (§4.1, §4.4).
5. **Interaction Test Labeling:** The arm-by-stratum interaction test is explicitly labeled as exploratory and low-power (§1.2, §3.1).
6. **Volunteer Time & Pilot Origin:** Volunteer annotation unit time updated to 5.0 min/item (35 items $\times$ 5.0 min = 175 min = 2.92 h, fitting within $\le 3.0$ h cap). Stated explicitly that the 10 pilot calibration items are drawn directly from the dev set (§5.1, §5.2).
7. **H2c Comparison Arm:** Maintained comparison as Arm A+ vs. Arm B in H2c latency hypothesis (§1.2).
8. **RQ3 Precision Caveat:** Stated that the two-phase cluster-bootstrap confidence interval will be reported as computed and may be wide due to finite sample constraints (§1.2, §3.3).
9. **Registration Hold:** Registration on OSF or Zenodo is strictly held until explicit human approval (§8, `docs/registration_record.md`).

> [!CAUTION]
> This protocol will be registered on OSF or Zenodo only upon explicit human approval. The repository commit SHA and the registration record in `docs/registration_record.md` constitute the immutable timestamp of the pre-registration. No alterations to confirmatory contrasts, hypotheses, or sample definitions are permitted post-registration.

---

## 1. Research Questions, Confirmatory Contrasts, and Hypotheses

### 1.1 Confirmatory vs. Exploratory Structure and Multiplicity Families

To eliminate experimental confounds while preserving statistical power under an economical sample, each RQ operates under an explicitly specified correction family:

- **RQ1 (Static Quality):** Confirmatory testing family consists of exactly **four planned pairwise contrasts** evaluated on the pooled $n = 90$ answerable items with Holm step-down correction ($\alpha_{\text{family}} = 0.05$):
  1. **Contrast 1 (A+ vs. B):** Effort-matched RAG vs. OKF-only Navigation. *Isolates representation (raw chunks vs. compiled concept files) under matched offline LLM preprocessing token budgets.*
  2. **Contrast 2 (A+ vs. C):** Effort-matched RAG vs. Hybrid. *Isolates pure vector retrieval over raw chunks vs. vector retrieval over compiled concepts.*
  3. **Contrast 3 (B vs. C):** OKF-only Navigation vs. Hybrid. *Isolates access mechanism (deterministic index navigation vs. vector similarity search) over an identical compiled bundle.*
  4. **Contrast 4 (A vs. A+):** Standard RAG vs. Effort-matched RAG. *Measures the standalone value of offline LLM chunk enrichment in standard RAG.*
  *Independence from Omnibus:* These planned pairwise contrasts do **not** depend on the omnibus Cochran's Q test (avoiding the gatekeeping fallacy).
- **RQ2 (Freshness):** Exactly **one primary confirmatory contrast**: Arm A+ vs. Arm B under the **immediate refresh policy, pooled across all change types** ($\alpha = 0.05$, two-sided). All other arms, refresh policies, and change-type breakdowns are exploratory.
- **RQ3 (Fidelity):** Parameter estimation with 95% confidence intervals; no null hypothesis family.
- **RQ4 (Economics):** Deterministic accounting and 2D break-even parameter space; no null hypothesis family.
- **RQ5a (Unanswerable Abstention):** **Descriptive estimation only** on $n = 20$ perturbation items (exact Clopper-Pearson intervals; no confirmatory hypothesis test).
- **RQ5b (Zombie Knowledge):** **Descriptive estimation only** on $n = 15$ deletion events (exact paired sign test intervals; no confirmatory hypothesis test).
- **RQ5c (Answerable Over-Refusal):** Exactly **one primary confirmatory contrast**: Arm A+ vs. Arm B on $n = 90$ answerable items ($\alpha = 0.05$, two-sided).
- **Sanity Floor & Exploratory Contrasts:** Arm A0 (closed-book control) is strictly a sanity floor for pre-training memorization. Arm B-plain is an exploratory format ablation. A vs. B and A vs. C are exploratory practitioner contrasts.

### 1.2 Research Questions and Hypotheses

#### RQ1 — Static Quality Under Matched Evidence-Token Budgets
- **H1a (Confirmatory, Primary Pooled Analysis):** Claim-level correctness on the **pooled $n = 90$ answerable test items** (combining Tier 1 natural and Tier 2 programmatic strata) differs across the four confirmatory contrasts (A+ vs B, A+ vs C, B vs C, A vs A+), evaluated via exact paired McNemar tests with Holm correction ($\alpha_{\text{family}} = 0.05$).
- **Stratified Subgroup Reporting & Interaction Test:** In addition to the primary pooled analysis, correctness is reported separately for Tier 1 (natural) and Tier 2 (programmatic) strata. We pre-register a formal test of the **Arm-by-Stratum Interaction** via mixed-effects logistic regression (§3.1), explicitly labeled as **exploratory and low-power**.
- **Equivalence Analysis (Uncorrected Estimation):** For each confirmatory pair on the $n = 90$ answerable items, we report the point estimate and paired two-sided 90% confidence interval for $\Delta = p_1 - p_2$. Equivalence is claimed **if and only if** the entire uncorrected 90% CI falls strictly within $[-10\text{ pp}, +10\text{ pp}]$ (approximate).  
  *Power caveat:* Because the standard error of $\hat{\Delta}$ at $n = 90$ with $\pi_d \approx 0.25$ is $\approx 5.27\text{ pp}$ (producing a 90% CI margin of error of $\approx \pm 8.67\text{ pp}$), **equivalence can be confirmed only if the observed difference is very near zero ($|\hat{\Delta}| \le 1\text{--}2\text{ pp}$)**. If the interval overlaps $\pm 10\text{ pp}$, the test is formally declared *inconclusive*.

#### RQ2 — Freshness Under Documentation Change
- **H2a (Confirmatory, Single Primary Contrast):** Stale-answer rate differs between Arm A+ and Arm B under the **immediate refresh policy, pooled across all change types**. Evaluated via **paired cluster bootstrap** (resampling change events with all arms' probe answers intact, 10,000 resamples), with **small-sample bias-corrected GEE** reported as sensitivity analysis.
- **H2c (Directional, Exploratory):** Propagation latency is lower for effort-matched RAG re-indexing (**Arm A+**) than for OKF (**Arm B**) under **automated LLM recompilation**, because vector index insertion has lower computational latency than full-bundle LLM recompilation and cross-reference updating.

#### RQ3 — Compilation Fidelity & Linter Efficacy
- **Estimation Framing:** Estimate the claim-level error rate of OKF-compiled concept files against source documentation using an automated LLM auditor screening all $\ge 300$ claims, coupled with a stratified human audit of $n = 40\text{--}60$ claims oversampling flagged errors.
- **Design-Aware Two-Phase Estimator:** True error rate is estimated via the Horvitz-Thompson / double-sampling estimator:
  $$\hat{P}_{\text{two-phase}} = \left(\frac{N_1}{N}\right) \bar{y}_1 + \left(\frac{N_0}{N}\right) \bar{y}_0$$
  where $N_1, N_0$ are machine-flagged and machine-cleared counts, and $\bar{y}_1, \bar{y}_0$ are human gold error rates in each stratum. Both the crude uncorrected machine rate $\hat{P}^* = N_1 / N$ and the corrected rate $\hat{P}_{\text{two-phase}}$ are reported.
- **Bootstrap Confidence Intervals & Precision Caveat:** 95% CIs generated by **cluster bootstrap across concept files**, with each bootstrap replication re-drawing concept files and re-executing the phase-2 stratified human sampling step (10,000 resamples).  
  *Caveat:* Due to the finite human audit sample ($n = 40\text{--}60$ claims), the resulting confidence interval will be reported exactly as computed and may be wide (nominal margin of error $\pm 5\text{--}10\text{ pp}$).
- **Linter Impact:** Pre/post comparison measuring absolute risk reduction ($\Delta_{\text{lint}}$) and relative error reduction with paired 95% CIs.

#### RQ4 — Maintenance Economics & 2D Break-Even Space
- **Primary Cost Unit:** **Total generative LLM tokens (prompt + completion tokens)**. Embedding model tokens for vector indexing are tracked and reported in secondary cost tables. GPU-seconds, wall-clock time, and human-minutes are evaluated in separate secondary tables.
- **2D Break-Even Model Over $(N, Q)$:** Total generative tokens over $N$ change events and $Q$ runtime queries is:
  $$\text{Total Tokens}_{\text{arm}}(N, Q) = T_{\text{setup}}^{\text{arm}} + N \cdot T_{\text{change}}^{\text{arm}} + Q \cdot T_{\text{query}}^{\text{arm}}$$
  The boundary $\Delta T(N, Q) = \text{Total Tokens}_{\text{OKF}}(N, Q) - \text{Total Tokens}_{\text{RAG}}(N, Q) = 0$ partitions the parameter space into four exhaustive cases:
  1. **Case 1 (Query-Driven Amortization):** $T_{\text{query}}^{\text{OKF}} < T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} > T_{\text{change}}^{\text{RAG}}$. Compiled knowledge is more expensive to update but cheaper per query. Break-even occurs above query volume:
     $$Q > Q^*(N) = \frac{(T_{\text{setup}}^{\text{OKF}} - T_{\text{setup}}^{\text{RAG}}) + N(T_{\text{change}}^{\text{OKF}} - T_{\text{change}}^{\text{RAG}})}{T_{\text{query}}^{\text{RAG}} - T_{\text{query}}^{\text{OKF}}}$$
  2. **Case 2 (RAG Dominance / No Break-Even):** $T_{\text{query}}^{\text{OKF}} \ge T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} \ge T_{\text{change}}^{\text{RAG}}$. Break-even region is **empty ($N^* = \infty, Q^* = \infty$)**; RAG strictly dominates across all workloads.
  3. **Case 3 (OKF Dominance):** $T_{\text{query}}^{\text{OKF}} < T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} < T_{\text{change}}^{\text{RAG}}$. Once initial setup tokens are amortized ($N \cdot \Delta T_{\text{change}} + Q \cdot \Delta T_{\text{query}} > \Delta T_{\text{setup}}$), OKF strictly dominates.
  4. **Case 4 (Update-Driven Amortization):** $T_{\text{query}}^{\text{OKF}} > T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} < T_{\text{change}}^{\text{RAG}}$. Break-even occurs in high-update regimes above:
     $$N > N^*(Q) = \frac{(T_{\text{setup}}^{\text{OKF}} - T_{\text{setup}}^{\text{RAG}}) + Q(T_{\text{query}}^{\text{OKF}} - T_{\text{query}}^{\text{RAG}})}{T_{\text{change}}^{\text{RAG}} - T_{\text{change}}^{\text{OKF}}}$$
  - **Ties:** If $T_{\text{change}}^{\text{OKF}} = T_{\text{change}}^{\text{RAG}}$ and $T_{\text{query}}^{\text{OKF}} < T_{\text{query}}^{\text{RAG}}$, break-even is $Q^* = \Delta T_{\text{setup}} / \Delta T_{\text{query}}$. If $T_{\text{query}}^{\text{OKF}} = T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} < T_{\text{change}}^{\text{RAG}}$, break-even is $N^* = \Delta T_{\text{setup}} / \Delta T_{\text{change}}$. If both are identical, OKF is strictly more expensive by $\Delta T_{\text{setup}}$ ($N^* = \infty$).

#### RQ5 — Selective Abstention and Knowledge Deletion
- **H5a (Descriptive, Item-Level):** On the unanswerable perturbation test subset ($n = 20$ items), binary **Correct Abstention** (1 = abstains, 0 = attempts answer) is reported descriptively with exact Clopper-Pearson 95% confidence intervals across all arms. No confirmatory significance claims are made due to sample size constraints.
- **H5b (Descriptive, Event-Level Zombie Knowledge):** Evaluated at the **deletion event level ($n = 15$ deletion events)** under immediate and batch refresh where deletions have propagated to each arm. An event is scored as zombie generation (1) if the arm generates a hallucinated/invalid answer on any probe associated with that deleted concept, and correct abstention (0) if it abstains across all probes. Reported descriptively with exact paired sign test intervals. No confirmatory significance claims are made.
- **H5c (Confirmatory, Item-Level Paired):** On the valid answerable test set ($n = 90$ items), binary **Over-Refusal** (1 = incorrectly abstains on answerable query, 0 = attempts answer) differs between Arm A+ and Arm B (exact McNemar test, $\alpha = 0.05$).
- **Descriptive Reporting:** Abstention Precision and Recall are reported descriptively with 95% percentile bootstrap confidence intervals.

---

## 2. Metrics

### 2.1 Primary Deterministic Metrics
| Metric | Operational Definition | Target RQ |
|---|---|---|
| **Claim-level Correctness** | Fraction of required atomic gold claims satisfied in the answer (on $n = 90$ answerable items) | RQ1, RQ2 |
| **Stale-answer Rate** | Fraction of post-change probes answered using invalidated pre-change information | RQ2 |
| **Propagation Latency** | Elapsed wall-clock seconds from commit to first correct probe generation (p50, p95) | RQ2 |
| **Recovery Rate** | Fraction of stale probes resolving to correct upon a subsequent refresh cycle | RQ2 |
| **Citation Correctness** | Precision: valid citations / total citations; Recall: cited required sources / all required | RQ1 |
| **Two-Phase Fidelity Error Rate** | Design-aware corrected error rate per 100 compiled claims (with concept-file cluster bootstrap 95% CI) | RQ3 |
| **Primary Token Cost** | Total generative LLM tokens (prompt + completion) logged per change event and per query | RQ4 |
| **Correct Abstention Rate** | Binary score on unanswerable items (1 = abstains, 0 = generates answer; descriptive exact CI) | RQ5a |
| **Event-Level Zombie Rate** | Binary score per deletion event ($n=15$: 1 = zombie generated on any probe, 0 = abstains; descriptive paired exact CI) | RQ5b |
| **Over-Refusal Rate** | Binary score on answerable items (1 = abstains, 0 = attempts answer; confirmatory McNemar) | RQ5c |

---

## 3. Statistical Analysis Plan

### 3.1 Static Benchmark (RQ1)
1. **Omnibus Test:** Cochran's Q test across arms A, A+, B, C on the pooled $n = 90$ answerable items (reported descriptively; does not gate planned contrasts).
2. **Confirmatory Planned Contrasts:** Exact paired McNemar tests on the pooled $n = 90$ answerable items:
   - A+ vs. B
   - A+ vs. C
   - B vs. C
   - A vs. A+
3. **Multiplicity Adjustment:** Holm step-down procedure applied across the four tests ($\alpha_{\text{family}} = 0.05$; per-step thresholds: $\alpha/4 = 0.0125, \alpha/3 = 0.0167, \alpha/2 = 0.025, \alpha/1 = 0.05$).
4. **Stratum Reporting & Interaction Model:** Correctness is reported separately for Tier 1 and Tier 2 strata. Arm-by-stratum interaction is tested via mixed-effects logistic regression:
   $$\text{logit}(P(Y_{ij} = 1)) = \beta_0 + \beta_{\text{arm}} \text{Arm}_i + \beta_{\text{stratum}} \text{Stratum}_j + \beta_{\text{inter}} (\text{Arm}_i \times \text{Stratum}_j) + u_j$$
   with question random effect $u_j \sim \mathcal{N}(0, \sigma_u^2)$, testing $H_0: \beta_{\text{inter}} = 0$ via likelihood ratio test (labeled exploratory and low-power).
5. **Effect Sizes:** Odds ratios on discordant pairs with **exact conditional Clopper-Pearson confidence intervals**.
6. **Equivalence Bounds:** Uncorrected paired 90% CI for $\Delta = p_1 - p_2$. Equivalence claimed if and only if $\text{CI}_{0.90} \subseteq [-10\text{ pp}, +10\text{ pp}]$ (approximate).

### 3.2 Change Probes and Clustered Analysis (RQ2)
- **Cluster Definition:** Change Event $k$ ($K = 40$), containing **all arms' answers across all $m = 3$ probes for that event**.
- **Primary Estimator:** **Paired cluster bootstrap** (resampling change events with replacement, 10,000 resamples).
- **Sensitivity Estimator:** Small-sample bias-corrected GEE (Kauermann-Carroll correction for $K = 40 \le 50$) with exchangeable working correlation.
- **Intra-cluster Correlation ($\rho$):** Estimated empirically from dev-set pilot change probes.

### 3.3 Fidelity Audit with Design-Aware Double Sampling (RQ3)
1. **Automated Screening:** Screening of $\ge 300$ atomic claims from compiled OKF concept files by a local LLM auditor into compliant (0) vs. error (1).
2. **Stratified Human Audit:** Human audits $n = 40\text{--}60$ claims oversampling auditor-flagged error claims.
3. **Two-Phase Estimation:** Point estimate computed via Horvitz-Thompson double-sampling estimator $\hat{P}_{\text{two-phase}}$ (§1.2). Both uncorrected machine rate $\hat{P}^*$ and corrected rate $\hat{P}_{\text{two-phase}}$ are reported.
4. **Cluster Bootstrap Confidence Intervals:** 95% CIs generated by **cluster bootstrap resampling across OKF concept files** (10,000 iterations), including the phase-2 sampling step in each replication. Explicitly acknowledged that this interval may be wide due to sample constraints.

### 3.4 Maintenance Economics (RQ4)
- Deterministic token tracking (input + output generative tokens).
- 2D break-even space $N^*(Q)$ partitioned into Cases 1–4 per §1.2.
- 95% BCa CI via bootstrap resampling over empirical change-event logs where Case 1 or Case 4 applies.

### 3.5 Selective Abstention & Knowledge Deletion (RQ5)
1. **Unanswerable Abstention (H5a):** Reported descriptively with exact Clopper-Pearson 95% CIs on $n = 20$ perturbation items.
2. **Zombie Knowledge (H5b):** Reported descriptively at the event level ($n = 15$ deletion events) with exact paired sign test intervals.
3. **Answerable Over-Refusal (H5c):** Paired exact McNemar test on $n = 90$ answerable items (Arm A+ vs. Arm B, $\alpha = 0.05$).
4. **Descriptive Precision/Recall:** Bootstrap 95% percentile CIs (10,000 resamples).

---

## 4. Benchmark Sizing, Two-Tier Design, and Simulation Power Analysis

### 4.1 Two-Tier Benchmark Sizing and Slicing
| Stratum | Description | Planned Item Range | Validation Standard |
|---|---|---|---|
| **Tier 1 (Natural Stratum)** | Realistic DevOps troubleshooting scenarios | **40–50 items** (~35 answerable, ~10 perturbation unanswerable) | **100% human-validated** by primary author; 35-item subset double-annotated blind by volunteer |
| **Tier 2 (Programmatic Stratum)**| Controlled parameter/config/CLI deprecation scenarios | **60–70 items** (~55 answerable, ~10 perturbation unanswerable) | **Gold by construction** from AST/spec rules; **10% human spot-check** (6–7 items) |
| **Total Test Benchmark** | Combined static test set | **100–120 items** (nominally **90 answerable + 20 unanswerable**) | Primary analysis on **pooled** set; strata reported separately |
| **Static Dev Set** | Hyperparameter tuning and prompt calibration | **60 items** | Proportional mix across DevOps topics; provides 10 calibration pilot items |
| **Change Probe Set** | Freshness and deletion probes | **120 evaluations** (40 events $\times$ 3 probes; exactly 15 deletion events) | 48 real-diff probes hand-validated; 72 synthetic probes by construction |

### 4.2 Exact Simulation Power Analysis & MDE (Seed = 42)

Power analysis executed via exact Monte Carlo simulation ($S = 20,000$ iterations) implemented in `src/analysis/power_analysis.py` with fixed RNG seed `42`. Discordant count $N_d \sim \text{Binomial}(n, \pi_d)$ is sampled randomly per run.

#### Actual Printed Output of `src/analysis/power_analysis.py`:
```
=== Power Analysis Simulation v2.6 (RNG Seed = 42, N_SIM = 20000) ===
Method: Random discordant pair count Nd ~ Binomial(n, pi_d) per simulation run.
Headline figure: Evaluated at strictest Holm threshold alpha_1 = 0.0125 (0.05/4).

--- 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 planned contrasts: A+ vs B, A+ vs C, B vs C, A vs A+) ---
Headline: Strictest Holm Threshold (alpha = 0.0125). Best-case: Unadjusted Nominal (alpha = 0.05).
  pi_d=0.15 (E[Nd]=14): MDE = 14.0 pp | Strictest Holm Power (a=0.0125) = 0.896 | Best-case Unadjusted Power (a=0.05) = 0.970
  pi_d=0.20 (E[Nd]=18): MDE = 16.0 pp | Strictest Holm Power (a=0.0125) = 0.833 | Best-case Unadjusted Power (a=0.05) = 0.945
  pi_d=0.25 (E[Nd]=22): MDE = 18.0 pp | Strictest Holm Power (a=0.0125) = 0.832 | Best-case Unadjusted Power (a=0.05) = 0.939
  pi_d=0.30 (E[Nd]=27): MDE = 20.0 pp | Strictest Holm Power (a=0.0125) = 0.840 | Best-case Unadjusted Power (a=0.05) = 0.940
  pi_d=0.35 (E[Nd]=31): MDE = 21.0 pp | Strictest Holm Power (a=0.0125) = 0.802 | Best-case Unadjusted Power (a=0.05) = 0.922

--- Equivalence Analysis Properties (n = 90, 90% CI for TOST at alpha=0.05) ---
  pi_d    Observed Delta (pp)    SE (pp)   90% CI Half-Width (pp)     Inside [-10, +10]?
----------------------------------------------------------------------------------------
  0.20                    0.0       4.71                     7.75      YES (Equivalence)
  0.20                    1.0       4.71                     7.75      YES (Equivalence)
  0.20                    2.0       4.71                     7.75      YES (Equivalence)
  0.20                    3.0       4.70                     7.74      NO (Inconclusive)
  0.25                    0.0       5.27                     8.67      YES (Equivalence)
  0.25                    1.0       5.27                     8.67      YES (Equivalence)
  0.25                    2.0       5.27                     8.66      NO (Inconclusive)
  0.25                    3.0       5.26                     8.65      NO (Inconclusive)
  0.30                    0.0       5.77                     9.50      YES (Equivalence)
  0.30                    1.0       5.77                     9.49      NO (Inconclusive)
  0.30                    2.0       5.77                     9.49      NO (Inconclusive)
  0.30                    3.0       5.76                     9.48      NO (Inconclusive)

--- 2. RQ2 Primary Freshness Contrast (Immediate policy, pooled across changes) [APPROXIMATE] ---
  K=40 change clusters, 3 probes/cluster -> M=120 evaluations per arm. Single contrast (alpha=0.05).
  Note: Labeled approximate due to cluster Neff asymptotic variance approximation.
  rho=0.20 -> Neff=86 (at pi_d=0.30, E[Nd]=26): MDE = 18.0 pp | Power (alpha=0.05) = 0.851
  rho=0.40 -> Neff=67 (at pi_d=0.30, E[Nd]=20): MDE = 20.0 pp | Power (alpha=0.05) = 0.847
  rho=0.60 -> Neff=55 (at pi_d=0.30, E[Nd]=16): MDE = 22.0 pp | Power (alpha=0.05) = 0.856

--- 3. RQ5c Over-Refusal on Answerable Items (n=90, single primary contrast: A+ vs B, alpha=0.05) ---
  pi_d=0.10 (E[Nd]=9):  MDE = 10.0 pp | Power (alpha=0.05) = 0.896
  pi_d=0.15 (E[Nd]=14): MDE = 12.0 pp | Power (alpha=0.05) = 0.842
  pi_d=0.20 (E[Nd]=18): MDE = 14.0 pp | Power (alpha=0.05) = 0.839

--- 4. RQ5a (n=20) and RQ5b (n=15 deletion events): Descriptive Power Profile ---
  RQ5a Perturbation Abstention (n=20, pi_d=0.30): Power at delta=20 pp is 0.198; Power at delta=30 pp is 0.584 (< 0.80)
  RQ5b Zombie Deletion Events (n=15 events, pi_d=0.35): Power at delta=20 pp is 0.182; Power at delta=35 pp is 0.647 (< 0.80)
  -> Confirms protocol decision: RQ5a and RQ5b are reported DESCRIPTIVELY with exact intervals, with NO significance claims.

Saved simulation results to runs/power/power_results.json (Script SHA256: 102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0)
```

### 4.3 Change Event Matrix (Exact Counts by Type and Source)
The $K = 40$ change events are pre-registered with exact stratified counts:
| Change Type | Real-Diff Events (Upstream Git) | Synthetic Events (Scripted AST) | Total Events | Probe Count ($3 \times \text{Events}$) |
|---|---|---|---|---|
| **Add** | 3 | 3 | 6 | 18 |
| **Modify** | 3 | 3 | 6 | 18 |
| **Delete** | 4 | 11 | 15 | 45 |
| **Contradict** | 3 | 3 | 6 | 18 |
| **Version** | 3 | 4 | 7 | 21 |
| **Total** | **16 events (48 probes)** | **24 events (72 probes)** | **40 events** | **120 probes** |

*Reconciliation Note:* Exactly 15 deletion events (4 real-diff, 11 synthetic) constitute the evaluation units for RQ5b. Because all 7 additional deletion events are generated synthetically by construction, human gold validation hours remain strictly unchanged (16 real events $\times$ 3 probes $\times$ 2.0 min = 96.0 min).

### 4.4 Synthetic Item Generators and Spot-Check Failure Rule
1. **Generator Unit Tests:** All synthetic item generators and AST transform scripts must pass automated unit tests verifying syntax validity, schema adherence, and non-triviality before generating benchmark items.
2. **Programmatic Spot-Check Zero-Tolerance Rule:** If the human spot-check of Tier 2 programmatic items (10% sample, 6–7 items) uncovers even **1 incorrect or flawed gold answer (error rate $> 0\%$)**, the entire programmatic batch is rejected. The generator script and AST templates must be debugged, unit tests updated, the batch regenerated, and an expanded 20% spot-check executed before any item can be frozen.

---

## 5. Human-Time Budget, Pilot Calibration, and Adaptation Rule

### 5.1 Recomputed Human-Time Budget Table (No Squeezing)

Every human task is computed explicitly as **units $\times$ unit time** adhering strictly to the hard cap of **$\le 10.0$ hours (600 minutes)**:

| Task Description | Units | Unit Time | Explicit Human Time (Minutes) | Explicit Human Time (Hours) | Protocol Standard / Governance |
|---|---|---|---|---|---|
| **Stratified Calibration Pilot** | 10 items | 5.0 min/item | 50.0 min | **0.83 h** | Stratified items drawn directly from the **dev set** |
| **Mid-Course Timing Check** | 1 check | 10.0 min | 10.0 min | **0.17 h** | Timing checkpoint after 25 Tier 1 natural items |
| **Tier 1 Natural Test Validation** | 45 items | 5.0 min/item | 225.0 min | **3.75 h** | Fully hand-validated by primary author (nominal range: 40–50 items) |
| **Tier 2 Programmatic Spot-Check** | 6 items | 5.0 min/item | 30.0 min | **0.50 h** | 10% spot-check of 65 programmatic items (gold by construction) |
| **Real-Diff Change Probe Golds** | 48 probes | 2.0 min/probe | 96.0 min | **1.60 h** | Pre/post gold answers for 16 real upstream git diff events |
| **Synthetic Change Probe Golds** | 72 probes | 0.0 min | 0.0 min | **0.00 h** | Generated by construction from synthetic edit AST scripts |
| **OKF Claim Fidelity Audit** | 40 claims | 1.5 min/claim | 60.0 min | **1.00 h** | Stratified human review of 40 claims oversampling auditor flags |
| **Failure Taxonomy Coding** | 15 errors | 2.5 min/item | 37.5 min | **0.63 h** | Qualitative coding of 15 system failures |
| **Judge Disagreement Check** | 12 items | 2.5 min/item | 30.0 min | **0.50 h** | Audit of exact-match vs judge disagreements capped at 12 items |
| **Dev Set Spot Review & Adjudication**| 10 items | 2.5 min/item | 25.0 min | **0.42 h** | Spot-check 10 dev items and adjudicate volunteer disagreements |
| **Total Human Author Time** | | | **563.5 min** | **9.39 h** | **Nominally within $\le 10.0$ hour cap** |
| **Volunteer Double Annotation** | 35 items | 5.0 min/item | 175.0 min | **2.92 h** | Independent double annotation of 35-item kappa subset ($\le 3.0$ h) |

### 5.2 Pilot-Triggered Adaptation Rule & Reconciled 70-Item Floor (Gate G3)
1. At Gate G3, the primary author executes the **10-item stratified calibration pilot** (drawn directly from the dev set) and logs exact elapsed wall-clock minutes ($T_{\text{pilot}}$). Unit speed is calculated as $\mu_{\text{unit}} = T_{\text{pilot}} / 10$.
2. The fixed non-test human overhead is exactly **$H_{\text{fixed}} = 5.14\text{ hours}$** ($308.5\text{ minutes}$), comprising pilot (0.83h), mid-course check (0.17h), real-diff probes (1.60h), claim audit (1.00h), failure taxonomy (0.63h), judge check (0.50h), and dev review/adjudication (0.42h).
3. The remaining budget available for static test item validation is:
   $$H_{\text{avail}} = 10.0 - 5.14 = 4.86\text{ hours} = 291.6\text{ minutes}$$
4. With Tier 2 programmatic items spot-checked at $10\%$, the adapted number of Tier 1 natural items is:
   $$N_{\text{tier1}}^{\text{adapted}} = \max\left(30, \left\lfloor \frac{291.6 - (0.10 \times N_{\text{tier2}} \times \mu_{\text{unit}})}{\mu_{\text{unit}}} \right\rfloor \right)$$
5. **Floor Reconciliation & Cap Override Governance:** The pre-registered floor $N_{\text{floor}} = 70\text{ items}$ assumes **$N_{\text{tier2}} = 40\text{ programmatic items}$** and **$N_{\text{tier1}} = 30\text{ natural items}$**.  
   *Cap Override Rule:* Scientific integrity of the 70-item floor takes precedence over the 10.0-hour budget cap. If the empirical pilot speed $\mu_{\text{unit}}$ is severely delayed such that completing 30 natural items pushes total human time beyond 10.0 hours (e.g., $\mu_{\text{unit}} > 8.0\text{ min/item}$), the author is authorized to exceed the 10.0-hour ceiling up to the exact time required to complete the 70-item floor. Any time overage beyond 10.0 hours must be logged with timestamped reasons in `docs/deviations.md` and explicitly disclosed in the manuscript.
6. **Worked Example at $\mu_{\text{unit}} = 6.0\text{ min/item}$ ($0.10\text{ hours/item}$):**
   - Suppose the pilot measures $\mu_{\text{unit}} = 6.0\text{ min/item}$.
   - With planned $N_{\text{tier2}} = 65\text{ items}$, the 10% spot check ($6.5 \approx 7\text{ items}$) consumes $7 \times 6.0 = \mathbf{42.0\text{ minutes}}$ ($0.70\text{ h}$).
   - Remaining time for Tier 1: $291.6 - 42.0 = \mathbf{249.6\text{ minutes}}$ ($4.16\text{ h}$).
   - Adapted Tier 1 natural items: $N_{\text{tier1}}^{\text{adapted}} = \lfloor 249.6 / 6.0 \rfloor = \mathbf{41\text{ items}}$.
   - Resulting test benchmark: $41\text{ natural} + 65\text{ programmatic} = \mathbf{106\text{ total test items}}$ (well above the 70-item floor).
7. If adaptation is triggered, the MDE is immediately recomputed via `src/analysis/power_analysis.py` for $N_{\text{test}}^{\text{adapted}}$, recorded in `docs/deviations.md`, and committed before freezing the test benchmark.

### 5.3 Inter-Annotator Agreement Protocol, Gap-Free Table, and Volunteer Fallback
The volunteer annotates the 35-item double-annotation subset **strictly blind to all LLM candidate drafts, model names, and arm identities**.

We evaluate **Cohen's Kappa ($\kappa$)**, **Gwet's $\text{AC}_1$**, and **Percent Agreement ($P_o$)**, reporting analytical 95% confidence intervals for $\kappa$ and $\text{AC}_1$:

| Condition / Metric Range | Interpretation | Action Required |
|---|---|---|
| **Tier 1:** ($\kappa \ge 0.70$ OR $\text{AC}_1 \ge 0.75$) **AND** $P_o \ge 85\%$ | High Agreement | Accept benchmark annotations immediately; adjudicate minor disagreements and log in `data/benchmark/adjudication.json`. |
| **Tier 2:** [($0.60 \le \kappa < 0.70$ OR $0.65 \le \text{AC}_1 < 0.75$) with $P_o \ge 80\%$] **OR** [($\kappa \ge 0.70$ OR $\text{AC}_1 \ge 0.75$) with $80\% \le P_o < 85\%$] | Moderate Agreement | Conduct targeted clarification review. Adjudicate all discordant items. Proceed with benchmark freeze; document the lower agreement and 95% CIs in *Threats to Validity*. |
| **Tier 3:** ($\kappa < 0.60$ AND $\text{AC}_1 < 0.65$) **OR** ($P_o < 80\%$) | Inadequate Agreement | **STOP Gate triggered.** Do not freeze benchmark. Comprehensively revise annotation guidelines, conduct re-training session, and independently re-annotate the 35-item subset. |

**Volunteer Fallback Protocol:**
If the independent volunteer annotator becomes unavailable:
- The primary author performs a **blinded self-reannotation of the 35 items after a mandatory washout period of at least 7 calendar days**.
- Evaluated and reported as **intra-rater agreement (test-retest reliability)**.
- Formally labeled in the manuscript's *Threats to Validity* as a **weaker reliability control** measuring individual temporal consistency rather than inter-subjective consensus.

---

## 6. Experimental Controls and Infrastructure

### 6.1 Model Configurations and Decoupling
- **Platform:** **macOS, 16GB RAM** (and 512GB SSD); larger secondary models and long evaluation runs executed on Kaggle GPU.
- **No hard-coded model weights in pre-registration:** Exact model digests, parameter sizes, and quantization formats will be determined and pinned at **Gate G1.5 (Compute Calibration)**.
- **Generator Diversity:** Primary generators must represent two distinct open-weight model families (e.g., Llama family and Qwen family).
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

The official immutable commit SHA, registration DOI, and test set hashes are maintained in `docs/registration_record.md`.
- **Deposit Policy:** Pre-registration deposit on OSF Registries is **strictly held** until explicit human approval, prior to executing evaluation runs on the test set.
