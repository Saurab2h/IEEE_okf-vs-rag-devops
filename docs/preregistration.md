# Pre-Registration — G0 (Revision 2.3)

**Study title:** Does Compiled Knowledge Stay Fresh? Update Propagation, Compilation Fidelity, and Maintenance Cost of OKF versus RAG for DevOps Assistants under Controlled Documentation Change.

**Version:** 2.3  
**Date:** 2026-11-21  
**Gate:** G0  
**Authors:** [Anonymous for review]  
**Changes from v2.2:**
1. Hardware specification updated to 16GB RAM and 512GB SSD; all absolute `file:///` paths removed (§6.1).
2. RQ1 claim-level correctness outcome strictly defined on the $n = 90$ answerable test items; power simulation recomputed on the actual $n = 90$ used (§1.2, §4.2).
3. H5a restricted to one primary confirmatory contrast (A+ vs. B); correction family explicitly stated for each RQ (§1.1, §1.2, §3.5).
4. Human time replanned at 5 min/item default; added pre-registered pilot-triggered adaptation rule with a test-size reduction floor ($N_{\text{floor}} = 70$) and MDE recomputation rule (§5.1, §5.2).
5. RQ3 claim fidelity protocol upgraded: oversampling auditor-flagged claims for human review, reporting auditor-human agreement, applying Rogan-Gladen sensitivity/specificity correction, and computing CIs via cluster bootstrap across concept files (§1.2, §3.3).
6. H4b break-even model established with total LLM tokens as the single primary cost unit (other cost dimensions reported in secondary analyses); break-even formalized as a 2D region over update count $N$ and query volume $Q$ with four exhaustive cases defined (§1.2, §3.4).
7. RQ2 cluster defined as containing all arms' answers to probes of that change event; small-sample bias-corrected GEE or paired cluster bootstrap specified as primary (§1.2, §3.2).
8. Power table relabeled to "Any-Contrast Power"; planned pairwise contrasts explicitly decoupled from the omnibus test; equivalence margin marked as approximate (§1.2, §3.1, §4.2).

> [!CAUTION]
> This protocol will be registered on OSF or Zenodo only upon explicit human approval. The repository commit SHA and the registration record in `docs/registration_record.md` constitute the immutable timestamp of the pre-registration. No alterations to confirmatory contrasts, hypotheses, or sample definitions are permitted post-registration.

---

## 1. Research Questions, Confirmatory Contrasts, and Hypotheses

### 1.1 Confirmatory vs. Exploratory Structure and Multiplicity Families

To eliminate experimental confounds while preserving statistical power under an economical sample, each RQ operates under an explicitly specified correction family:

- **RQ1 (Static Accuracy):** Confirmatory testing family consists of exactly **four planned pairwise contrasts** evaluated on the $n = 90$ answerable items with Holm step-down correction ($\alpha_{\text{family}} = 0.05$):
  1. **Contrast 1 (A+ vs. B):** Effort-matched RAG vs. OKF-only Navigation. *Isolates representation (raw chunks vs. compiled concept files) under matched offline LLM preprocessing token budgets.*
  2. **Contrast 2 (A+ vs. C):** Effort-matched RAG vs. Hybrid. *Isolates pure vector retrieval over raw chunks vs. vector retrieval over compiled concepts.*
  3. **Contrast 3 (B vs. C):** OKF-only Navigation vs. Hybrid. *Isolates access mechanism (deterministic index navigation vs. vector similarity search) over an identical compiled bundle.*
  4. **Contrast 4 (A vs. A+):** Standard RAG vs. Effort-matched RAG. *Measures the standalone value of offline LLM chunk enrichment in standard RAG.*
  *Independence from Omnibus:* These planned pairwise contrasts do **not** depend on the omnibus Cochran's Q test (avoiding the gatekeeping fallacy).
- **RQ2 (Freshness):** Exactly **one primary confirmatory contrast**: Arm A+ vs. Arm B under the **immediate refresh policy, pooled across all change types** ($\alpha = 0.05$, two-sided). All other arms, policies, and breakdowns are exploratory.
- **RQ3 (Fidelity):** Parameter estimation with 95% confidence intervals; no null hypothesis family.
- **RQ4 (Economics):** Deterministic accounting and 2D break-even parameter space; no null hypothesis family.
- **RQ5a (Unanswerable Abstention):** Exactly **one primary confirmatory contrast**: Arm A+ vs. Arm B on $n = 20$ perturbation items ($\alpha = 0.05$, two-sided).
- **RQ5b (Zombie Knowledge):** Exactly **one directional contrast**: Arm A+ vs. Arm B on $n \ge 15$ deletion probes ($\alpha = 0.05$, one-sided; exploratory/low-power).
- **RQ5c (Answerable Over-Refusal):** Exactly **one primary confirmatory contrast**: Arm A+ vs. Arm B on $n = 90$ answerable items ($\alpha = 0.05$, two-sided).
- **Sanity Floor & Exploratory Contrasts:** Arm A0 (closed-book control) is strictly a sanity check for pre-training memorization. Arm B-plain is an exploratory format ablation. A vs. B and A vs. C are exploratory practitioner contrasts.

### 1.2 Research Questions and Hypotheses

#### RQ1 — Static Quality Under Matched Evidence-Token Budgets
- **H1a (Confirmatory, Two-sided):** Claim-level correctness on the **$n = 90$ answerable test items** differs across the four confirmatory contrasts (A+ vs B, A+ vs C, B vs C, A vs A+), evaluated via exact paired McNemar tests with Holm correction ($\alpha_{\text{family}} = 0.05$).
- **Equivalence Analysis (Uncorrected Estimation):** For each confirmatory pair on the $n = 90$ answerable items, we report the point estimate and paired two-sided 90% confidence interval for $\Delta = p_1 - p_2$. Equivalence is claimed **if and only if** the entire uncorrected 90% CI falls strictly within $[-10\text{ pp}, +10\text{ pp}]$ (approximate).  
  *Power caveat:* Because the standard error of $\hat{\Delta}$ at $n = 90$ with $\pi_d \approx 0.25$ is $\approx 5.0\text{ pp}$ (producing a 90% CI margin of error of $\approx \pm 8.2\text{ pp}$), **equivalence can be confirmed only if the observed difference is very near zero ($|\hat{\Delta}| \le 1\text{--}2\text{ pp}$)**. If the interval overlaps $\pm 10\text{ pp}$, the test is formally declared *inconclusive*.

#### RQ2 — Freshness Under Documentation Change
- **H2a (Confirmatory, Single Primary Contrast):** Stale-answer rate differs between Arm A+ and Arm B under the **immediate refresh policy, pooled across all change types**. Evaluated via clustered GLMM / GEE where the cluster unit encompasses all arms' probe answers for that change event ($K = 40$ events, $m = 3$ probes/event).
- **H2c (Directional, Exploratory):** Propagation latency is lower for standard RAG re-indexing (Arm A) than for OKF (Arm B) under **automated LLM recompilation**, because vector index insertion has lower computational latency than full-bundle LLM recompilation and cross-reference updating.

#### RQ3 — Compilation Fidelity & Linter Efficacy
- **Estimation Framing:** Estimate the claim-level error rate of OKF-compiled concept files against source documentation using an automated LLM auditor over $\ge 300$ claims, validated via a stratified human audit of $n = 60$ claims oversampling flagged errors.
- **Sensitivity/Specificity Correction:** Apply the Rogan-Gladen estimator to correct for auditor false positives and false negatives, reporting auditor-human agreement ($\kappa$, $\text{AC}_1$, $P_o$).
- **Clustered Resampling:** Construct 95% confidence intervals by **cluster bootstrap resampling across OKF concept files** (10,000 resamples).
- **Linter Impact:** Pre/post comparison measuring absolute risk reduction ($\Delta_{\text{lint}}$) and relative error reduction with paired 95% CIs.

#### RQ4 — Maintenance Economics & 2D Break-Even
- **H4a (Deterministic Accounting):** Primary cost metric: **total LLM tokens (prompt + completion tokens)**. Secondary metrics (GPU-seconds, wall-clock time, human-minutes) evaluated in separate secondary tables.
- **H4b (2D Break-Even Region Over $N$ and $Q$):**
  $$\text{Total Tokens}_{\text{arm}}(N, Q) = T_{\text{setup}}^{\text{arm}} + N \cdot T_{\text{change}}^{\text{arm}} + Q \cdot T_{\text{query}}^{\text{arm}}$$
  The break-even boundary $\Delta T(N, Q) = 0$ partitions the $(N, Q)$ plane into four exhaustive cases:
  1. **Case 1 (Query-Driven Amortization):** $T_{\text{query}}^{\text{OKF}} < T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} > T_{\text{change}}^{\text{RAG}}$. Compiled knowledge is more expensive to update but cheaper per query. Break-even occurs above a critical query volume:
     $$Q > Q^*(N) = \frac{(T_{\text{setup}}^{\text{OKF}} - T_{\text{setup}}^{\text{RAG}}) + N(T_{\text{change}}^{\text{OKF}} - T_{\text{change}}^{\text{RAG}})}{T_{\text{query}}^{\text{RAG}} - T_{\text{query}}^{\text{OKF}}}$$
  2. **Case 2 (RAG Dominance / No Break-Even):** $T_{\text{query}}^{\text{OKF}} \ge T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} \ge T_{\text{change}}^{\text{RAG}}$. OKF is more expensive per update and per query. The break-even region is **empty ($N^* = \infty, Q^* = \infty$)**; RAG strictly dominates across all workloads.
  3. **Case 3 (OKF Dominance):** $T_{\text{query}}^{\text{OKF}} < T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} < T_{\text{change}}^{\text{RAG}}$. OKF is cheaper per update and per query. Once initial setup tokens are amortized, OKF strictly dominates.
  4. **Case 4 (Update-Driven Amortization):** $T_{\text{query}}^{\text{OKF}} > T_{\text{query}}^{\text{RAG}}$ and $T_{\text{change}}^{\text{OKF}} < T_{\text{change}}^{\text{RAG}}$. OKF is cheaper to update but more expensive per query. Break-even occurs in high-update, low-query regimes.

#### RQ5 — Selective Abstention and Knowledge Deletion
- **H5a (Confirmatory, Item-Level Paired):** On the unanswerable perturbation test subset ($n = 20$ items), the item-level paired binary outcome of **Correct Abstention** (1 = successfully abstains, 0 = attempts/hallucinates answer) differs between Arm A+ and Arm B (exact McNemar test, $\alpha = 0.05$). All other arm contrasts are exploratory.
- **H5b (Directional, Paired Exact Test, Zombie Knowledge):** On the deletion-derived probe subset ($n \ge 15$ deletion events) evaluated under an **immediate or batch refresh policy** where deletions have been propagated to each arm:
  Arm B exhibits a higher rate of zombie generation (and lower correct abstention) than Arm A+ because compiled concept files may retain ghost claims even after source passages are excised.  
  *Statistical specification:* Directional one-sided paired exact sign test on discordant deletion probes ($n \ge 15$). Labeled as **low-power / exploratory confirmation**.
- **H5c (Confirmatory, Item-Level Paired):** On the valid answerable test set ($n = 90$ items), the item-level paired binary outcome of **Over-Refusal** (1 = incorrectly abstains on answerable query, 0 = attempts answer) differs between Arm A+ and Arm B (exact McNemar test, $\alpha = 0.05$).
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
| **Corrected Fidelity Error Rate** | Rogan-Gladen corrected errors per 100 compiled claims (with concept-file cluster bootstrap 95% CI) | RQ3 |
| **Primary Token Cost** | Total LLM tokens (prompt + completion) logged per change event and per query | RQ4 |
| **Correct Abstention Rate** | Binary score on unanswerable items (1 = abstains, 0 = generates answer) | RQ5a, RQ5b |
| **Over-Refusal Rate** | Binary score on answerable items (1 = abstains, 0 = attempts answer) | RQ5c |

---

## 3. Statistical Analysis Plan

### 3.1 Static Benchmark (RQ1)
1. **Omnibus Test:** Cochran's Q test across arms A, A+, B, C on the $n = 90$ answerable items (reported descriptively; does not gate planned contrasts).
2. **Confirmatory Planned Contrasts:** Exact paired McNemar tests on $n = 90$ answerable items:
   - A+ vs. B
   - A+ vs. C
   - B vs. C
   - A vs. A+
3. **Multiplicity Adjustment:** Holm step-down procedure applied across the four tests ($\alpha_{\text{family}} = 0.05$).
4. **Effect Sizes:** Odds ratios on discordant pairs with **exact conditional Clopper-Pearson confidence intervals**.
5. **Equivalence Bounds:** Uncorrected paired 90% CI for $\Delta = p_1 - p_2$. Equivalence claimed if and only if $\text{CI}_{0.90} \subseteq [-10\text{ pp}, +10\text{ pp}]$ (approximate).

### 3.2 Change Probes and Clustered Analysis (RQ2)
- **Cluster Definition:** The cluster is the **Change Event $k$ ($K = 40$)**, which contains **all arms' answers across all $m = 3$ probes for that event** ($K \times 3 \times |\text{Arms}|$ total observations).
- **Primary Estimator:** Small-sample bias-corrected GEE (Kauermann-Carroll / Mancl-DeRouen bias correction for $K = 40 \le 50$) with exchangeable working correlation, testing $\beta_{\text{arm}} = 0$ for Arm A+ vs. Arm B under immediate refresh, OR paired cluster bootstrap (resampling entire change event clusters with replacement, 10,000 resamples).
- **Intra-cluster Correlation ($\rho$):** Estimated empirically from dev-set pilot change probes.

### 3.3 Fidelity Audit with Sensitivity/Specificity Correction (RQ3)
1. **Automated Extraction & Audit:** Automated extraction of $\ge 300$ atomic claims from compiled OKF concept files, audited by a local LLM auditor into compliant (0) vs. error (1).
2. **Stratified Human Validation:** Human audits a stratified sample of $n = 60$ claims:
   - $100\%$ of auditor-flagged error claims (up to 30 claims).
   - Random sample of auditor-cleared claims ($\ge 30$ claims).
3. **Auditor Performance:** Calculate auditor sensitivity ($Se$), specificity ($Sp$), Cohen's $\kappa$, and Gwet's $\text{AC}_1$.
4. **Rogan-Gladen Adjusted Prevalence:**
   $$\hat{P}_{\text{corrected}} = \frac{\hat{P}^* + Sp - 1}{Se + Sp - 1}$$
   where $\hat{P}^*$ is the crude machine error rate.
5. **Cluster Bootstrap Confidence Intervals:** 95% CIs generated by **cluster bootstrap resampling across OKF concept files** (10,000 iterations).

### 3.4 Maintenance Economics (RQ4)
- Deterministic token tracking (input + output).
- 2D break-even space $N^*(Q)$ partitioned into Cases 1–4 per §1.2.
- 95% BCa CI via bootstrap resampling over empirical change-event logs where Case 1 or Case 4 applies.

### 3.5 Selective Abstention & Knowledge Deletion (RQ5)
1. **Unanswerable Abstention (H5a):** Paired exact McNemar test on $n = 20$ perturbation items (Arm A+ vs. Arm B, $\alpha = 0.05$).
2. **Zombie Knowledge (H5b):** One-sided paired exact sign test on discordant deletion probes ($n \ge 15$, Arm A+ vs. Arm B, $\alpha = 0.05$).
3. **Answerable Over-Refusal (H5c):** Paired exact McNemar test on $n = 90$ answerable items (Arm A+ vs. Arm B, $\alpha = 0.05$).
4. **Descriptive Precision/Recall:** Bootstrap 95% percentile CIs (10,000 resamples).

---

## 4. Benchmark Sizing and Exact Simulation Power Analysis

### 4.1 Benchmark Sizing and Slicing
| Benchmark Component | Item Count | Composition | Purpose |
|---|---|---|---|
| **Static Test Set** | **110 items** | **90 answerable** (factual, procedural, diagnostic, multi-hop) + **20 perturbation unanswerable** | Primary static evaluation (RQ1 on $n=90$, RQ5a on $n=20$, RQ5c on $n=90$) |
| **Static Dev Set** | **60 items** | 50 answerable + 10 unanswerable | Hyperparameter tuning, prompt calibration |
| **Change Probe Set** | **~120 items** | 40 change events $\times$ 3 probes (direct, paraphrase, dependent); **$\ge 15$ events are deletions** | Freshness evaluation (RQ2, RQ5b) |

### 4.2 Exact Simulation Power Analysis & MDE (Seed = 42)

Power analysis executed via exact Monte Carlo simulation ($S = 20,000$ iterations) implemented in `src/analysis/power_analysis.py` with fixed RNG seed `42`.

#### Simulation Results by Analysis:
| Analysis | Sample Size ($n$) | Design Parameters | Discordance ($\pi_d$) | Expected $n_d$ | Exact MDE (pp) | Per-Contrast Power | Any-Contrast Power |
|---|---|---|---|---|---|---|---|
| **RQ1 Confirmatory** | **$n = 90$** (answerable) | 4 contrasts, Holm $\alpha_{\text{family}}=0.05$ | 0.15 | 14 | **12.0 pp** | 0.824 | 0.970 |
| | | | 0.20 | 18 | **15.0 pp** | 0.884 | 0.999 |
| | | | 0.25 | 22 | **17.0 pp** | 0.847 | 0.994 |
| | | | 0.30 | 27 | **18.0 pp** | 0.819 | 0.993 |
| | | | 0.35 | 31 | **20.0 pp** | 0.843 | 0.998 |
| **RQ2 Primary** | $M = 120$ ($K=40, m=3$) | Single contrast, $\alpha=0.05$, clustered | $\rho=0.20 \to N_{\text{eff}}=86$ | 26 | **17.0 pp** | 0.816 | 0.816 |
| | | | $\rho=0.40 \to N_{\text{eff}}=67$ | 20 | **18.0 pp** | 0.802 | 0.802 |
| | | | $\rho=0.60 \to N_{\text{eff}}=55$ | 16 | **22.0 pp** | 0.847 | 0.847 |
| **RQ5a Abstention** | $n = 20$ (unanswerable) | Single contrast, $\alpha=0.05$ | 0.30 | 6 | **29.0 pp** | 0.904 | 0.904 |
| | | | 0.40 | 8 | **39.0 pp** | 0.903 | 0.903 |
| **RQ5b Zombie Deletion**| $n = 15$ (deletions) | Directional one-sided, $\alpha=0.05$ | 0.35 | 5 | **33.0 pp** | 0.867 | 0.867 |
| | | | 0.50 | 8 | **41.0 pp** | 0.841 | 0.841 |
| **RQ5c Over-Refusal** | $n = 90$ (answerable) | Single contrast, $\alpha=0.05$ | 0.10 | 9 | **9.0 pp** | 0.926 | 0.926 |
| | | | 0.15 | 14 | **12.0 pp** | 0.839 | 0.839 |
| | | | 0.20 | 18 | **13.0 pp** | 0.805 | 0.805 |

**Methodological Implications:**
- **RQ1 ($n = 90$):** Under realistic discordance ($\pi_d \in [0.20, 0.25]$), the honest MDE is **$15.0$ to $17.0\text{ pp}$**. Differences smaller than $15\text{ pp}$ cannot be distinguished from chance under family-wise control.
- **RQ2 ($N_{\text{eff}} \approx 67$):** Primary freshness contrast detects effects $\ge 18.0\text{ pp}$ at $\rho = 0.40$.
- **RQ5 Slices:** High statistical power for answerable over-refusal ($9\text{--}13\text{ pp}$ MDE); modest statistical power for perturbation abstention ($29\text{ pp}$) and zombie deletion probes ($33\text{ pp}$), which are explicitly reported as low-power / exploratory tests.

---

## 5. Human-Time Budget, Pilot Calibration, and Adaptation Rule

### 5.1 Replanned Human-Time Budget Table (Planning Baseline: 5 min/item)

To avoid optimistic bias, human validation tasks are initially modeled at a conservative planning standard of **5.0 min/item** until empirical pilot data replace it.  
Because a naive manual execution of all tasks at 5.0 min/item would require **~15.5 hours** (exceeding the hard $\le 10.0$ hour budget), the pre-registered protocol establishes an explicit tiered division of human effort:

| Task Description | Nominal Planning Unit Time | Full Scale Units | Full Scale Human Time | Pre-Registered Protocol Scope | Planned Budget Hours |
|---|---|---|---|---|---|
| **Pilot Timing Calibration** | 5.0 min/item | 10 items | 0.83 h | Timed pilot of 10 items at Gate G3 to calibrate exact unit speeds | **0.83 h** |
| **Static Test Validation** | 5.0 min/item | 110 items (90 ans + 20 unans) | 9.17 h | Subject to Pilot-Triggered Adaptation Rule (§5.2) | **5.50 h** (at adapted/spot rate) |
| **Real-Diff Probe Golds** | 2.5 min/probe | 48 probes (16 events $\times$ 3) | 2.00 h | Human validates pre/post gold answers against upstream git diffs | **1.50 h** |
| **Synthetic Probe Golds** | 0.0 min | 72 probes (24 events $\times$ 3) | 0.00 h | **Validated by construction** from synthetic edit scripts / AST diffs | **0.00 h** |
| **OKF Claim Fidelity Audit** | 1.5 min/claim | $\ge 300$ claims | 7.50 h | **Stratified Subsample:** Human validates $n = 60$ claims (oversampling auditor flags) | **1.00 h** |
| **Failure Taxonomy Coding** | 2.5 min/error | Up to 100 errors | 4.17 h | Human codes a stratified sample of **20 failed queries** | **0.50 h** |
| **Judge Validation Disagreements** | 2.5 min/item | Disagreement pool | 1.50 h | Human audits disagreements capped at **15 items** | **0.40 h** |
| **Dev Set Spot Review & Adjudication**| — | — | 0.50 h | Spot-check 10 dev items and adjudicate volunteer disagreements | **0.27 h** |
| **Total Human Author Time** | | | **25.67 h** | | **10.00 h** (hard cap) |
| **Volunteer Annotator Time** | 4.0 min/item | 35 items | 2.33 h | Independent double annotation of 35-item kappa subset | **2.33 h** ($\le 3.0$ h) |

### 5.2 Pilot-Triggered Adaptation Rule (Gate G3)
1. At Gate G3, the primary author annotates a **10-item calibration pilot** and logs exact elapsed wall-clock minutes ($T_{\text{pilot}}$). Unit speed is calculated as $\mu_{\text{unit}} = T_{\text{pilot}} / 10$.
2. Projected total human hours are calculated as:
   $$H_{\text{projected}} = \mu_{\text{unit}} \times N_{\text{test}} + H_{\text{probes}} (1.5\text{h}) + H_{\text{audit}} (1.0\text{h}) + H_{\text{errors}} (0.5\text{h}) + H_{\text{judge}} (0.4\text{h}) + H_{\text{adj}} (0.27\text{h})$$
3. **Adaptation Trigger:** If $H_{\text{projected}} > 10.0\text{ hours}$, the static test set size is automatically reduced to the maximum fitting number:
   $$N_{\text{test}}^{\text{adapted}} = \max\left(N_{\text{floor}}, \left\lfloor \frac{10.0 - 3.67}{\mu_{\text{unit}}} \right\rfloor \right)$$
   where the pre-registered floor is **$N_{\text{floor}} = 70\text{ items}$** (55 answerable + 15 unanswerable).
4. If $N_{\text{test}}$ is adapted, the MDE is immediately recomputed via `src/analysis/power_analysis.py` for $N_{\text{test}}^{\text{adapted}}$, logged in `docs/deviations.md`, and committed before freezing the test set.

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
- **No hard-coded model weights in pre-registration:** Exact model digests, parameter sizes, and quantization formats will be determined and pinned at **Gate G1.5 (Compute Calibration)** based on local Apple Silicon 16GB RAM constraints and Kaggle environment availability.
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
- **Deposit Action:** `docs/preregistration.md` will be deposited on OSF Registries only upon explicit human approval, prior to executing evaluation runs on the test set.
