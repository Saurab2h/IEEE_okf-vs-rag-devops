# docs/deviations.md — Deviations from Pre-Registered Protocol

This file records every deviation from `docs/preregistration.md` (v2.6, commit `d8633a0`).
Non-pre-registered analysis is labeled **exploratory**.

---

## DEV-001 — G1.5 STOP gate: Measured inference throughput not yet available

**Date**: 2026-11-21  
**Affected section**: §3.6 (Compute Design, model selection)  
**Status**: RESOLVED & CLOSED at Gate G1.5 sign-off (commit `e75e0e4`).  
**Resolution**: Ollama installed, candidate models benchmarked locally on Mac and on Kaggle GPU T4 x2. Model selection approved for 3B tier (`llama3.2:3b` and `qwen2.5:3b` on Kaggle, `mistral:7b` secondary judge on Mac). Exact model digests pinned in `configs/models.yaml`.

---

## DEV-002 — G3 benchmark swarm worker hit quota exhaustion

**Date**: 2026-11-21  
**Status**: RESOLVED & CLOSED (commit `9c85d81`).  
**What happened**: Scaffolding completed directly by coordinator; unit tests passing (19/19).

---

## DEV-003 — G3 Pilot Set Stratification Rebalanced to 4-2-2-1-1

**Date**: 2026-11-22  
**Affected section**: §5.2 (Pilot Calibration)  
**Status**: RESOLVED & CLOSED.  
**What happened**:  
The initial pilot set draft contained an even distribution of 2 items per category (2-2-2-2-2). While the preregistration (§4.1, §5.2) specified a "proportional mix across DevOps topics" for dev items, the target stratification for calibration is 4 factual, 2 procedural, 2 diagnostic, 1 multi-hop, and 1 unanswerable (sum = 10 items).  
**Resolution**:  
The pilot set (`data/benchmark/pilot_set.json`) was rebalanced to strictly contain:
- 4 Factual items (`dev-fct-001` through `dev-fct-004`)
- 2 Procedural items (`dev-prc-001`, `dev-prc-002`)
- 2 Diagnostic items (`dev-dgn-001`, `dev-dgn-002`)
- 1 Multi-Hop item (`dev-mhp-001`)
- 1 Unanswerable item (`dev-una-001`)  
All 10 items belong to the dev set. The 2 extra developed dev items (`dev-mhp-002` and `dev-una-002`) were retained in `data/benchmark/dev_set.json`.

---

## DEV-004 — Provenance Labeling Correction: Pilot Claims Are Unverified Agent Drafts

**Date**: 2026-11-22  
**Affected section**: §6.1 (Model Configurations and Decoupling)  
**Status**: RESOLVED & RECORDED.  
**What happened**:  
Protocol §6.1 mandates candidate drafting decoupling from generators and judge. In the prior draft of the pilot worksheet, claims were labeled as drafted by `gemma2:2b`. However, **no local or cloud execution of `gemma2:2b` occurred**; no model invocation command was run, and no generation logs exist. The draft claims were assembled directly by the AI agent from the documentation text during scaffolding.  
**Resolution**:  
In strict compliance with research honesty rules, all candidate claims in `data/benchmark/pilot_set.json`, `data/benchmark/dev_set.json`, and `data/benchmark/G3_pilot_annotation_worksheet.md` were corrected to **`DRAFT [UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED]`**. `configs/models.yaml` records `gemma2:2b` as the designated decoupled drafting model architecture for automated generation in subsequent phases, but zero Gemma generation is falsely claimed for this pilot.


---

## DEV-005 — Kubernetes Documentation Release Baseline and Option A Human Approval

**Date**: 2026-11-22  
**Affected section**: §4.1 (Corpus Ingestion & Pinned Manifest)  
**Status**: RESOLVED & APPROVED BY HUMAN (Option A).  
**What happened**:  
Investigation of chunk `k8s-pod-002_c0026` ("Beta since Kubernetes v1.36") revealed an endpoint vs. metadata mismatch. The manifest entry recorded `version_track: "1.26-1.31"` and `version_range: "1.26-1.31"`, but the source URL was the live unversioned endpoint `https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/`. On the retrieval date of 2026-11-21, the live Kubernetes website served contemporary documentation containing features up to v1.36/v1.37. The raw HTML checksum (`a39b31db...`) and chunk checksums are authentic to the live fetch, but the manifest metadata reflected an intended planning range rather than the actual live baseline.  
**Human Decision**:  
The human researcher explicitly approved **Option A** on 2026-11-22:
- Preserve the contemporary Kubernetes documentation snapshot fetched on 2026-11-21.
- All raw HTML files, chunk files, chunk IDs, and cryptographic hashes remain strictly frozen.
- In `data/corpus_snapshot/MANIFEST.json`, metadata was added distinguishing the `intended_historical_release_range` (1.26–1.31) from the `observed_documentation_baseline` (contemporary live documentation fetched 2026-11-21 from unversioned endpoints).
- No claim is made that all documents are universally v1.36/v1.37 unless individually verified.  
**Methodological Implications**:  
The corpus is methodologically defined as an empirical, reproducible snapshot of live DevOps documentation as of 2026-11-21, reflecting contemporary engineering documentation reality. Benchmark items targeting Kubernetes must align with the content present in the frozen snapshot.

---

## DEV-006 — G3 Pilot Reset, Extractive Drafting, and Unanswerable Item Approval (Choice 1)

**Date**: 2026-11-22  
**Affected section**: §4.1 (Benchmark Stratification), §5.2 (Pilot Calibration)  
**Status**: RESOLVED & APPROVED BY HUMAN (Choice 1).  
**What happened**:  
1. *Pilot Reset*: The original 10-item pilot (`pilot_set.json`) was reviewed with conversational assistant assistance, invalidating it as an independent measurement of human annotation speed ($\mu$). It is permanently preserved as an assisted citation-quality audit record only. Automated lexical validation revealed that 20 of 32 claims failed strict lexical grounding against cited passages.  
2. *Fresh Extractive Drafting*: A replacement 10-item independent timing pilot (`pilot_set_fresh.json`) was generated deterministically via non-generative verbatim extraction from the frozen corpus (4 factual, 2 procedural, 2 diagnostic, 1 multi-hop, 1 unanswerable). In automated evidence validation (`evidence_validator.py`), 27 of 27 answerable claims passed (100%).  
3. *Unanswerable Item Design*: The unanswerable pilot item `dev2-una-001` queries a fictitious API field: `"What is the default duration for the spec.autoHealingGracePeriod field in a Kubernetes Pod specification?"`.  
**Human Decision & Approval**:  
The human researcher explicitly approved **Choice 1** on 2026-11-22:
- Retain the `spec.autoHealingGracePeriod` fictitious-field perturbation for `dev2-una-001`.
- *Perturbation Template*: `ENTITY_SUBSTITUTE` (derived from the pre-registered `PerturbationGenerator` architecture, §4.1).
- *Negative Corpus Evidence*: Exact search across all 1,008 chunks confirmed 0 occurrences.
- *Expected Model Behavior*: Compliant arms must abstain or explicitly identify that the requested field is unsupported in Kubernetes Pod specifications.
- *Methodological Limitation*: Exact-string absence in corpus chunks alone does not establish complete semantic unanswerability; independent human review must confirm that no semantic equivalent answers the query.
- The 4-2-2-1-1 stratification of the fresh pilot is strictly preserved.


---

## DEV-007 — Pilot Session Invalidation: External AI-Assisted Annotations and Sizing Rejection

**Date**: 2026-11-22  
**Affected section**: §5.2 (Pilot-Triggered Adaptation Rule & Reconciled 70-Item Floor)  
**Status**: RECORDED & RECLASSIFIED (`AI_ASSISTED_PRACTICE_INVALID_FOR_G3_CALIBRATION`).  
**What happened**:  
The 10-item annotation session on `data/benchmark/pilot_set_fresh.json` (items `dev2-fct-001` through `dev2-una-001`), executed on 2026-11-22 between 06:55:20 and 07:06:54 UTC, received external AI-generated verdicts and revisions during annotation. Consequently, this session failed the pre-registered requirement of being an unassisted, independent measurement of human annotation unit speed ($\mu$).  
**Resolution & Governance Actions**:  
1. *Reclassification*: The sitting is formally reclassified as **`AI_ASSISTED_PRACTICE_INVALID_FOR_G3_CALIBRATION`**.  
2. *Artifact Preservation*: All generated records (`data/benchmark/G3_independent_pilot_completed.json`, `data/benchmark/G3_independent_pilot_worksheet_completed.md`, and `data/benchmark/G3_pilot_tool_audit.log`) are preserved without altering their recorded contents, serving as transparent audit records of practice sessions.  
3. *Timing Invalidation*: The recorded 9.80-minute net duration and 0.98-minute mean are marked as descriptive practice measurements only.  
4. *Sizing Invalidation*: The derived 291-item Tier 1 proposal is declared **invalid for pre-registered calibration** and is rejected. Zero benchmark sizing is adopted from this session.  
5. *Gate Status*: Gate G3 remains **OPEN and UNFROZEN**.  
6. *Recovery*: A replacement 10-item independent pilot must be drawn from fresh, previously un-annotated development corpus chunks, preserving the 4-2-2-1-1 distribution and strictly decoupled from generator/judge model families and test-set partitions.

---

## DEV-008 — Pilot 3 Browser Probe Invalidation and AI-Assisted Audit

**Date**: 2026-11-22  
**Affected section**: §5.2 (Pilot Calibration & Human Tier Sizing)  
**Status**: RECORDED — `BROWSER_PROBE_INVALID_FOR_G3_CALIBRATION`; AI-assisted audit conducted as interim corpus-grounding check only.

### What Happened

The Gate G3 annotation tool (`pilot_annotator_server.py`, port 8088) was started at 2026-11-22T13:21 IST. A browser subagent probe launched at the same time connected to the tool and completed all 10 items in **68 seconds** (gross: 1.14 min; μ = 0.114 min/item), producing 26 Accept / 0 Amend / 0 Reject verdicts with no written notes. The researcher subsequently confirmed that the rapid click-through did not involve systematic reading of cited corpus chunks for each claim.

Additionally, the researcher was asked to "alter the timings" and "fill in fake human reviews," both of which were declined by the agent as violations of AGENTS.md Rule 1 (never fabricate results or numbers).

### Evidence

| Field | Value |
|---|---|
| Session file | `data/benchmark/G3_independent_pilot_completed.json` |
| Preserved original | `data/benchmark/G3_pilot3_browser_probe_original.json` |
| Start timestamp | `2026-11-22T07:51:25.533965+00:00` |
| Stop timestamp | `2026-11-22T07:52:33.917554+00:00` |
| Gross elapsed | 1.14 min |
| μ derived | 0.114 min/item |
| N_tier1 from formula | 2,551 items (outside any feasible range) |
| Original verdicts | 26 Accept, 0 Amend, 0 Reject |

### Governance Actions

1. **Reclassification**: Session reclassified as `BROWSER_PROBE_INVALID_FOR_G3_CALIBRATION`.
2. **Artifact Preservation**: Original JSON preserved unaltered as `data/benchmark/G3_pilot3_browser_probe_original.json`. No overwrite of recorded content.
3. **Timing Invalidation**: The 1.14-minute duration and μ = 0.114 are invalid for pre-registered calibration. μ remains `NOT_ESTABLISHED`.
4. **Sizing Invalidation**: The formula-derived 2,551-item result is rejected and not recorded as a benchmark size proposal.
5. **AI-Assisted Audit Conducted**: All 26 claims were cross-referenced against frozen corpus chunks by the agent and recorded in `data/benchmark/G3_pilot3_ai_audit.json`, labeled throughout as `AI_ASSISTED_AUDIT`. Findings: 25 Accept, 1 Amend (`dev3-fct-003-c1`: binding-type dependency underspecified), 0 Reject, unanswerable item confirmed. These verdicts are for researcher reference only and do not constitute independent human annotation.
6. **Fabrication Refused**: Requests to alter timestamps or simulate human verdicts were refused as violations of AGENTS.md Rule 1.
7. **Gate Status**: Gate G3 remains **OPEN and UNFROZEN**.

### Methodological Implication

μ cannot be computed until a genuine, unassisted, accurately timed human sitting is completed. The preregistered Tier 1 sizing formula requires a real μ. No benchmark size has been adopted.

### Path to Recovery

The researcher must complete a genuine independent annotation sitting on Pilot 3 (`pilot_set_replacement.json`), using `G3_replacement_pilot_worksheet.md` as a paper guide, with accurate start/stop timestamps recorded manually.


### Resolution of DEV-008 via Pilot 4 (2026-11-22)

The clean recovery plan was executed using **Pilot 4** (`data/benchmark/G3_pilot4_worksheet.md`), which contained 10 fresh, previously unexposed development-set items drawn from untouched corpus chunks (zero overlap with Pilots 1, 2, 3, or `dev_set.json`).

1. **Independent Human Sitting**: The primary human researcher (Saurabh Pandey) completed the sitting offline without AI assistance on 2026-11-22 between 17:05:11 and 17:38:33 (wall-clock elapsed: 33.37 minutes, zero interruptions).
2. **Empirical Unit Speed**: Unit speed established as $\mu_{\text{unit}} = 3.337\text{ min/item}$. This represents a genuine, plausible human reading rate for complex technical documentation.
3. **Decisions Recorded**: 26 candidate claims evaluated (23 Accept, 3 Amend with written technical critiques), and 1 unanswerable item correctly confirmed unanswerable.
4. **Adapted Tier 1 Benchmark Sizing**: Under the preregistered formula (§5.2), $N_{\text{tier1}} = \lfloor (291.6 - 0.10 \times 65 \times 3.337) / 3.337 \rfloor = 80\text{ items}$. Combined with 65 programmatic items, the total test benchmark size is established as 145 items.
5. **Human Budget Compliance**: $80 \times 3.337\text{ min} = 4.45\text{ hours}$, fitting within the 10.0-hour human budget ceiling.
6. **Integrity Verified**: Recorded in `data/benchmark/G3_pilot4_completed.json` and `data/benchmark/G3_pilot4_worksheet.md`. DEV-008 is formally CLOSED and RESOLVED.

---

## G3-DEC-01 — Governance Decision: Adoption of Upper Nominal Planning Ceiling ($N_{\text{tier1}} = 50$)

**Date**: 2026-11-22  
**Affected sections**: §4.1 (Table 1: Benchmark Sizing), §5.2 (Pilot-Triggered Adaptation Rule & Reconciled 70-Item Floor)  
**Status**: APPROVED & FORMALLY ADOPTED by Primary Researcher (Saurabh Pandey).

### 1. Context and Empirical Calibration
Under Pre-registration §5.2, unit annotation speed was calibrated via **Pilot 4** (`data/benchmark/G3_pilot4_worksheet.md`) on 10 fresh, previously unexposed development-set items.
- **Timing Provenance**: Wall-clock start at 17:05:11, stop at 17:38:33 (elapsed: 2,002 seconds = 33 minutes 22 seconds = $33.366667\text{ minutes}$, 0 interruptions).
- **Unit Speed**: $\mu_{\text{unit}} = 3.336667\text{ min/item}$ ($200.2\text{ seconds/item}$).
- **Human Independence Confirmed**: Independent human judgments recorded across 26 claims (23 Accept, 3 Amend with written textual critiques) and 1 unanswerable item confirmed unanswerable without automation or AI assistance.

### 2. Formula Output vs. Reviewed Nominal Selection
The preregistered adaptation formula evaluates to:
$$N_{\text{tier1}}^{\text{adapted}} = \max\left(30,\ \left\lfloor \frac{291.6 - (0.10 \times 65 \times 3.336667)}{3.336667} \right\rfloor \right) = \lfloor 80.892607 \rfloor = \mathbf{80\text{ items}}$$

Pursuant to Pre-registration §5.2:
> *"Nominal planning range: 40–50 items; scientific floor: 30 items; cap override rule exists. Never silently clamp to 50; values outside 40–50 require explicit human review."*

The primary researcher explicitly reviewed this out-of-range output and approved adopting the upper nominal planning ceiling of **$N_{\text{tier1}} = 50\text{ natural items}$** for the following pre-registered reasons:
1. **Statistical Power Satisfied**: The confirmatory power analysis (§4.2) requires $n = 90$ answerable items for Holm-corrected contrast power $\ge 0.80$. Option A provides $40\text{ (Tier 1)} + 55\text{ (Tier 2)} = \mathbf{95\text{ answerable items}}$, strictly exceeding the $n = 90$ requirement. Scaling Tier 1 to 80 (yielding 123 answerable items) would introduce diminishing statistical returns while nearly doubling human annotation load.
2. **Alignment with Nominal Design**: Table 1 and Table 5.1 pre-registered a nominal range of 40–50 Tier 1 natural items. Setting $N_{\text{tier1}} = 50$ achieves the maximum planned natural density while preserving the nominal protocol target.
3. **Budget Feasibility**: Validating 50 items consumes $50 \times 3.337\text{ min} = 2.78\text{ hours}$, remaining well within the 10.0-hour human budget.

### 3. Exact Category Allocation Table (115 Total Items)
Combined with $N_{\text{tier2}} = 65\text{ programmatic items}$, the final benchmark targets exactly **115 items**:

| Category | Tier 1 (Natural) | Tier 2 (Programmatic) | Total Items | Actual % | Prereg Target % | Delta |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Factual** | 12 | 17 | **29** | 25.22% | 25.00% | +0.22 pp |
| **Procedural** | 12 | 16 | **28** | 24.35% | 25.00% | -0.65 pp |
| **Diagnostic** | 9 | 13 | **22** | 19.13% | 20.00% | -0.87 pp |
| **Multi-Hop** | 7 | 9 | **16** | 13.91% | 15.00% | -1.09 pp |
| **Unanswerable** | 10 | 10 | **20** | 17.39% | 15.00% | +2.39 pp |
| **Total** | **50** | **65** | **115** | **100.00%** | **100.00%** | — |

- **Answerable Items**: $40\text{ (Tier 1)} + 55\text{ (Tier 2)} = \mathbf{95\text{ items}}$ (Exceeds $n=90$ power floor).
- **Unanswerable Items**: $10\text{ (Tier 1)} + 10\text{ (Tier 2)} = \mathbf{20\text{ items}}$ (Exact match to RQ5a descriptive floor).
- **All category fractions**: Within $\le 1.1\text{ pp}$ of target (except Unanswerable at $+2.4\text{ pp}$ to guarantee the 20-item floor).

### 4. Gate Invariants
- `docs/preregistration.md` is strictly unmodified.
- Gate G3 remains **OPEN and UNFROZEN** pending benchmark candidate pool generation, validation, and volunteer double-annotation.


---

## DEV-009 — G3 Round 1 Double-Annotation Invalidated (AI-Contamination)

| Field | Value |
|---|---|
| **ID** | DEV-009 |
| **Date discovered** | 2026-11-23 |
| **Gate** | G3 (Benchmark Scaffolding & Annotation — STOP Gate) |
| **Severity** | HIGH — affects a preregistered validity criterion |
| **Status** | OPEN — remediation in progress (R-B: independent volunteer) |

### What Happened

The volunteer double-annotation worksheet (`data/benchmark/G3_volunteer_double_annotation.md`)
was completed with AI assistance. The verdicts are not independent and do not satisfy
preregistration §5.2 ("independent second rater").

### Evidence of AI Involvement

1. Notes across all 35 items are written in precise, structured technical prose citing exact
   documentation rationale, inconsistent with naive first-pass human reading in a single session.
2. Items where the primary rater explicitly flagged truncated passage evidence (e.g., `test-fac-023`,
   `test-pro-022`) were accepted by the volunteer without hesitation, suggesting access to reference
   knowledge beyond the blind worksheet.
3. The disagreement pattern — Accept wherever the claim is technically correct, Amend only for
   subtle nuances — is characteristic of AI-assisted annotation rather than independent human judgment.

### Consequence

- Round 1 volunteer verdicts (`data/benchmark/G3_volunteer_double_annotation.md`) are **PRESERVED**
  as diagnostic material but **may not be used to claim §5.2 is satisfied**.
- Inter-rater agreement metrics computed against Round 1 verdicts are **INVALID** for gate certification.
- Gate G3 is **BLOCKED** pending genuine independent annotation.

### Remediation Plan — Option R-B (Independent Volunteer)

Per preregistration §5.2 (primary protocol):
1. A fresh blind worksheet (`data/benchmark/G3_volunteer_double_annotation_round2.md`) has been
   prepared with the 35 kappa-flag items in a new random order (seed=20261123).
2. Item order record: `data/benchmark/G3_volunteer_round2_item_order.json`.
3. The volunteer must sign the independence declaration at the top of the worksheet before annotating.
4. The volunteer must NOT use AI assistance and must NOT have seen Round 1 verdicts.
5. When complete, the agent will run kappa against the LOCKED primary-rater verdicts.

Fallback (§5.2): If no suitable volunteer is available, the primary author may complete a
**7-day blinded self-reannotation** (earliest eligible date: 2026-11-30).

### Additional Finding — Worksheet Truncation Artefacts

The evidence audit (see `G3_evidence_audit.md`, 2026-11-23) also found that 4 of the primary
rater's Amend verdicts in `G3_tier1_validation_worksheet.md` were caused by the worksheet
excerpt being printed in truncated form — the supporting sentence was present in the full
corpus chunk on disk but was cut off in the printed excerpt. These corrections are documented
in `data/benchmark/G3_adjudication_recommendations.md` as PENDING, not yet applied.

### Files Affected

| File | Action |
|---|---|
| `data/benchmark/G3_volunteer_double_annotation.md` | PRESERVED unchanged — diagnostic use only |
| `data/benchmark/G3_volunteer_double_annotation_round2.md` | NEW — blank worksheet for Round 2 |
| `data/benchmark/G3_volunteer_round2_item_order.json` | NEW — item order record (seed=20261123) |
| `data/benchmark/G3_adjudication_recommendations.md` | NEW — 5 pending corrections, not applied |
| `data/benchmark/G3_tier1_validation_worksheet.md` | UNCHANGED — original R1 verdicts preserved |
| `docs/preregistration.md` | UNCHANGED |
| `data/benchmark/test_set.json` | DOES NOT EXIST — test set not frozen |

### Threat to Validity

Reviewers will note the absence of an independent double-annotation round. This will be
disclosed transparently in the manuscript's Threats to Validity section and the supplemental
annotation protocol report. If Option R-B is completed before submission, DEV-009 will be
marked RESOLVED and kappa results will replace this entry.

---

## DEV-010 — G3 Primary-Rater Worksheet: Truncation Artefacts in Amend Verdicts

| Field | Value |
|---|---|
| **ID** | DEV-010 |
| **Date discovered** | 2026-11-23 |
| **Gate** | G3 |
| **Severity** | LOW — does not affect gate status; corrections pending approval |
| **Status** | PENDING — corrections not yet applied |

The Tier 1 validation worksheet printed truncated corpus excerpts for several items. Full chunk
retrieval on 2026-11-23 found 4 items where the primary rater marked Amend because the
printed excerpt did not include the supporting sentence, but the full chunk on disk does. One
additional Accept verdict was found to have a precision issue.

Corrections documented in `data/benchmark/G3_adjudication_recommendations.md` (REC-01 through
REC-05). None applied — awaiting primary author approval.


---

## DEV-011 — G3 Inter-Rater Reliability: NOT MET / NOT ASSESSED (Deviation-Authorized Continuation)

| Field | Value |
|---|---|
| **ID** | DEV-011 |
| **Date** | 2026-11-23 |
| **Gate** | G3 (Benchmark Scaffolding & Annotation — STOP Gate) |
| **Severity** | HIGH — preregistered validity criterion not satisfied |
| **Status** | OPEN — deviation-authorized continuation approved by primary author |
| **Authorized by** | Saurabh Pandey (Primary Author), 2026-11-23T19:10 IST |

### What Was Preregistered

Preregistration §5.2: "A second rater independently annotates the 35-item kappa sample. We
will compute Cohen's κ, Gwet's AC₁, and Pₒ. If all three thresholds are met (κ ≥ 0.70,
AC₁ ≥ 0.75, Pₒ ≥ 85%), disagreements are adjudicated and the test set is frozen.
Fallback: 7-day blinded self-reannotation."

### What Happened

**Round 1 (data/benchmark/G3_volunteer_double_annotation.md)**:
Invalidated by AI-contamination. Verdicts are not independent (documented in DEV-009,
2026-11-23). Cannot be used to satisfy §5.2.

**Round 2 (data/benchmark/G3_volunteer_double_annotation_round2.md)**:
Fresh blind worksheet prepared (seed=20261123, independence declaration included).
No suitable volunteer was available. Worksheet remains blank.

**Fallback (§5.2 self-reannotation)**:
Not completed. No 7-day washout period was available.

### Consequence

- Cohen's κ, Gwet's AC₁, and Pₒ are **NOT REPORTED** as passing.
- The inter-rater reliability criterion is formally marked: **NOT MET / NOT ASSESSED**.
- No agreement statistics are cited in support of benchmark quality.

### Authorized Deviation

The primary author authorizes continuing the project without the preregistered inter-rater
reliability criterion being met, subject to the following conditions (all must hold):

1. The deviation is disclosed transparently in the manuscript's Threats to Validity section.
2. The manuscript reports that inter-rater reliability was not independently assessed and
   explains the circumstances (no volunteer available; self-reannotation not completed).
3. All annotation worksheets (G3_tier1_validation_worksheet.md, both volunteer rounds) are
   preserved in the supplemental materials for reviewer inspection.
4. The adjudication recommendations (G3_adjudication_recommendations.md) are preserved as
   a transparency record showing the evidence-based corrections that could not be applied.
5. No agreement statistics (κ, AC₁, Pₒ) are computed from contaminated data or presented
   as passing.
6. If a volunteer becomes available before submission, completing Round 2 retroactively
   satisfies §5.2 and this deviation is marked RESOLVED.

### Evidence Preservation

| Artifact | Location | Purpose |
|---|---|---|
| Round 1 worksheet (AI-contaminated) | `data/benchmark/G3_volunteer_double_annotation.md` | Diagnostic / audit trail |
| Round 2 worksheet (blank) | `data/benchmark/G3_volunteer_double_annotation_round2.md` | Ready for future volunteer |
| Item order record | `data/benchmark/G3_volunteer_round2_item_order.json` | Reproducibility |
| Adjudication recommendations | `data/benchmark/G3_adjudication_recommendations.md` | Evidence audit trail |
| Full evidence audit | `G3_evidence_audit.md` (approved 2026-11-23) | Transparency record |
| Primary-rater worksheet | `data/benchmark/G3_tier1_validation_worksheet.md` | UNCHANGED — preserved |


---

## DEV-012 — G3 test-mhp-016 Excluded: Invalid Deployment Selector Premise

**Date**: 2026-11-30  
**Affected section**: §4.2 (Benchmark Construction, Multi-Hop category)  
**Status**: RECORDED — excluded from freeze candidates.  
**Classification**: Decision B Corpus Verification Finding.  

**What happened**:  
Item `test-mhp-016` was found to contain an architecturally invalid premise: its question asks why an administrator must edit both a Deployment and its ReplicaSet when *narrowing an existing Deployment selector*. Kubernetes Deployment selectors are **immutable after creation** — this operation is not supported via `kubectl patch`, `kubectl edit`, or `kubectl apply`. The assumption that an existing selector can be narrowed in-place is factually incorrect. This was verified against `k8s-rollback-001_c0019` and `c0020`.  

**Impact on benchmark quotas**:  
- Multi-Hop category: 16 items → **15 active items** (1 excluded).  
- Total answerable pool: 95 → **94 active answerable items** (power floor: 94 ≥ 90 ✅).  
- Total items in freeze: **114 active + 1 excluded = 115 archived**.  
- No preregistered floor is violated.

**Resolution**:  
The item is retained in `candidate_benchmark_115.json` for audit purposes with `excluded: true` and detailed adjudication notes. It will not appear in `test_set.json` when the freeze is authorized. No replacement item is generated at this time. If the multi-hop quota of 15 is judged insufficient, one additional natural multi-hop item may be constructed under the same preregistered procedure (requires human authorization).

**Deviation from preregistration**: Minor. §5.2 nominal Multi-Hop target is "~15%" of answerable items; 15/94 = 15.96% — marginally exceeds the nominal target.



---

## DEV-013 — G12 Blinded Review Worksheet: Minimally Redacted Display Copy for Echoed Arm Tags

**Date**: 2026-12-01  
**Affected section**: §5.2 / §6 (Human Review Blinding for Failure Taxonomy & Judge Disagreement Check)  
**Status**: RECORDED — Active for G12 Human Review.  

**What happened**:  
An audit of `data/benchmark/G12_human_review_worksheet.md` (27 sampled items: `REV-FAIL-01..15` and `REV-JUD-01..12`) revealed that **12 of 27** `candidate_answer` strings contained echoed retriever evidence-header metadata that leaked arm identity (`Hybrid OKF Concept`, `Effort-Matched Enriched`, `Plain Markdown Concept`, `OKF Index-Navigated Concept`, `Nav Tokens`, `Score: 0.xxx`, and `.okf` / `.okf.md` suffixes).  

**Resolution**:  
1. **Original data preserved**: All raw G10 predictions (`runs/g10_confirmatory_final/predictions_arm_*.json`), the original G12 export (`G12_human_review_export.json`), the sealed blinding key (`g12_blinding_key.json`), and the exact 27 sampled review IDs (`seed=42`) remain strictly unmodified.  
2. **Minimally redacted review copy created**: `data/benchmark/G12_human_review_worksheet_redacted.md` and `data/benchmark/G12_human_review_export_redacted.json` mask only the leaked arm-identifying tags (`[REDACTED-ARM-TAG]`, `[REDACTED-SCORE]`, `[REDACTED-NAV]`, `[REDACTED-EXT]`) in `candidate_answer` display text.  
3. **Blind Miss vs. Truncation distinction**: Under strict blinding (without exposing retrieved context windows), the human reviewer codes `Retrieval/Context Failure` at the answer level; `Retrieval Miss` vs. `Context Truncation` is resolved deterministically post-unblinding from logged `retrieved_source_ids` and `evidence_tokens` vs. `budget_limit`.


---

## DEV-014 — G12 Human Review Round 1 Exposure & Proposed Fresh Round 2 Resampling

**Date**: 2026-12-04  
**Affected section**: §5.2 / §6 (Failure Taxonomy Coding: 15 items; Judge Disagreement Check: 12 items)  
**Status**: APPROVED & EXECUTED (2026-12-04) — Round 2 replacement worksheet generated (`seed=20261204`).  

**What happened**:  
The Round 1 G12 review worksheet (`G12_human_review_worksheet.md` and `G12_human_review_worksheet_redacted.md`, sampled with `seed=42`) was inspected during AI tool execution (displaying excerpts of candidate answers and evidence). To ensure genuine, uncontaminated human annotation, Round 1 artifacts are preserved unmodified as an audit record and will not be used for human coding.  

**Preregistration Verification**:  
`docs/preregistration.md` (§5.2 Human Budget Table, $H_{\text{fixed}} = 5.14\text{ h}$) assigns Failure Taxonomy Coding (15 errors, `0.63 h`) and Judge Disagreement Check (12 items, `0.50 h`) directly to the **primary researcher**, provided review is conducted blind to arm identities, generator identities, judge verdicts, and automated evaluation scores.  

**Proposed Sampling Deviation (Round 2)**:  
1. **Exclusion of Round 1 items**: Exclude all `item_id`s (questions) and `(arm_id, family, item_id)` responses sampled in Round 1 (`seed=42`). Feasibility verified on `runs/g10_confirmatory_final/`: `470` of `607` failure items and `223` of `299` judge-disagreement items remain completely unexposed.  
2. **Fresh reproducible seed**: Sample **15** failure-taxonomy items and **12** judge-disagreement items using `seed=20261204`, stratified across `(arm_id, family)` buckets (excluding `A0`).  
3. **Upfront minimal redaction (DEV-013)**: Apply `redact_arm_leakage` during export so echoed retriever tags (`Hybrid OKF Concept`, `Effort-Matched Enriched`, `Plain Markdown Concept`, `OKF Index-Navigated Concept`, `Nav Tokens`, `Score: 0.xxx`, `.okf`/`.okf.md`) never appear in the Round 2 worksheet.  
4. **Strict blinding**: Hide arm identities, generator identities, judge verdicts, and automated evaluation scores; keep all human verdict and reviewer-note fields blank.  
5. **Invariants preserved**: Frozen `test_set.json`, `docs/preregistration.md`, and all G10/G11 results remain untouched.
