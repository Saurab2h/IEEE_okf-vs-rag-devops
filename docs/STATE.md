# STATE.md — Session Log

## Current Phase
**Phase A — Foundations**
**Current Gate: G3 (STOP) — Benchmark Scaffolding & Pilot Set Annotation — Preparation**

## Free-Resource Inventory (confirmed 2026-11-22)
- **Hardware:** Apple Silicon Mac (M-series), 16 GB RAM, 512 GB SSD, no discrete GPU
- **GPU notebooks:** Kaggle (~30 GPU-h/week free; T4 x2 bills 2.0 GPU-h/wall-h, max 15.0 elapsed h/wk) and Google Colab (free tier)
- **Annotators:** 1 primary annotator (human, ≤10 hours) + 1 volunteer (≤3 hours for 35-item kappa subset)
- **Domain:** Domain 1 only — Kubernetes/Docker/deployment/rollback/incident response
- **Ollama:** Installed and operational on local Mac; models pulled: `llama3.2:3b`, `qwen2.5:3b`, `mistral:7b`, `llama3.1:8b`, `qwen2.5:7b`

## Status
- [x] G0: Pre-registration v2.6 finalized (`docs/preregistration.md`) — commit `d8633a0`, tag `prereg-v2.6`
- [x] G1: Repo layout, locked dependencies, arm scaffolding, caching backend, run logger, smoke test (19 tests pass, 60 smoke queries) — commit `9c85d81`
- [x] G1.5: Compute calibration complete — Approved 3B tier (`llama3.2:3b`, `qwen2.5:3b` on Kaggle T4 x2, `mistral:7b` secondary judge on Mac). Kaggle GPU telemetry verified (SHA-256: `28abc95142a8e82dfbd967aca1d73ef3df3fe4d5fc5a39416aca21ee2dd8c813`).
- [x] G2: Corpus snapshot & manifest sign-off — 39 docs (16.15 MB HTML) verified, licenses confirmed, persistent archive created (`6b72df097521a0ac71e3dab08c43b2da392ec138991f521b7b99c42565fc4320`).
- [ ] **G3 STOP — Benchmark Scaffolding & Pilot Set Annotation**: 115-item candidate benchmark pool SCAFFOLDED & VALIDATED (115/115 items pass schema, 35-item kappa sample flagged). Author review & double-annotation pending.

## Human Actions Required to Unblock G1.5

1. `brew install ollama` (one-time)
2. `ollama serve &`
3. `ollama pull llama3.2:3b && ollama pull qwen2.5:3b && ollama pull llama3.1:8b && ollama pull qwen2.5:7b && ollama pull mistral:7b`
4. `python src/analysis/benchmark_inference.py` → paste output into `docs/gates/G1.5_compute_calibration.md` Section 2
5. Tell the agent: measured tok/s, chosen model tier (3B or 7-8B), execution route (Kaggle or local)
6. `python src/corpus/fetch_corpus.py` → seeds G2 corpus snapshot

## Last Session (2026-11-22)

**Done:**
- G1 complete and committed (`9c85d81`)
- G1.5 complete and signed off: compute calibration benchmarked, 3B models selected (`llama3.2:3b`, `qwen2.5:3b`, `mistral:7b`), digests pinned in `configs/models.yaml`
- G2 complete: 39 docs fetched, chunked into 1,008 chunks, manifest and chunks verified with 0 fence splits
- G3 Methodological Decisions Approved & Implemented:
  - **Option A approved**: Contemporary 2026-11-21 Kubernetes documentation snapshot preserved. `data/corpus_snapshot/MANIFEST.json` conservatively updated with `intended_historical_release_range` (1.26–1.31) and `observed_documentation_baseline`. Raw HTML and chunks remain frozen. Documented in DEV-005.
  - **Choice 1 approved**: Retained `spec.autoHealingGracePeriod` fictitious-field perturbation (`ENTITY_SUBSTITUTE`) for unanswerable item `dev2-una-001` (0 occurrences across 1,008 chunks). Documented in DEV-006.
  - **Original assisted pilot excluded** from independent timing (preserved as citation-quality review audit record only).
  - **Fresh 10-item pilot prepared** (`pilot_set_fresh.json`) via deterministic non-generative extraction; automated evidence validator passes 10/10 items and 27/27 claims (100%).
  - **Timing worksheet corrected**: `data/benchmark/G3_independent_pilot_worksheet.md` updated with uncapped adaptation formula `max(30, floor((291.6 - 0.10 * 65 * mu) / mu))` and governance rules (nominal range 40–50, scientific floor 30, no silent clamping).
  - All 19 unit tests passing (`make test`).

**Current Status & Invariants:**
- **Gate G3 remains OPEN and UNFROZEN**.
- **Pilot Session Reclassified as Practice (DEV-007)**: The 2026-11-22 timing sitting was classified as `AI_ASSISTED_PRACTICE_INVALID_FOR_G3_CALIBRATION`. The 9.80-minute duration and $\mu = 0.98\text{ min/item}$ are recorded as descriptive practice measurements only.
- **Tier 1 Sizing Unadopted**: The 291-item calculation is invalid for pre-registered calibration and rejected. No benchmark sizing has been adopted.
- **Artifacts Preserved**: `G3_independent_pilot_completed.json`, `G3_independent_pilot_worksheet_completed.md`, and `G3_pilot_tool_audit.log` are preserved unaltered as practice audit records.
- **Final test set NOT generated or frozen**.
- **Model evaluations NOT executed**.

**Not done (Awaiting Human Action):**
- Review and approval of the proposed recovery procedure for a replacement 10-item independent pilot.
- Independent, unassisted human annotation sitting on the replacement pilot.
- Pre-registered Tier 1 sizing calculation from genuine independent calibration.
- Full benchmark item generation and verification.
- Double annotation by volunteer (35 items) and agreement assessment ($\kappa \ge 0.70$).
- Generation and freezing of the final test split.

## Session Update (2026-11-22 — continuation)

**Done this session:**
- Created `data/benchmark/G3_replacement_pilot_worksheet.md` (Pilot 3, dev3-* items, 588 lines)
  - 10 items in correct distribution: 4 Factual · 2 Procedural · 2 Diagnostic · 1 Multi-Hop · 1 Unanswerable
  - 26 candidate atomic claims with blank `[ ] Accept / Amend / Reject` verdicts
  - Full timing tables (Sections 1, 4, 5) with blank fields
  - Governance rules: uncapped formula `max(30, floor((291.6 - 6.5·μ) / μ))`, floor 30, nominal range 40–50, no silent clamping
  - Deviation appendix (DEV-004 through DEV-007)
  - Unanswerable item (dev3-una-001): `spec.quantumEncryptionKeyRef`, ENTITY_SUBSTITUTE, 0 occurrences/1,008 chunks
- Updated `src/benchmark/pilot_annotator_server.py`: PILOT_PATH → `pilot_set_replacement.json`
- Updated `src/benchmark/pilot_annotator_cli.py`: PILOT_PATH → `pilot_set_replacement.json`

**All verification checks PASS:**
- `make test`: 19/19 passed
- `evidence_validator.py data/benchmark/pilot_set_replacement.json`: 10/10 items, 26/26 claims PASS (100%)
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` ✓ UNCHANGED
- `data/benchmark/test_set.json`: CONFIRMED does not exist
- Worksheet verdict fields: 27 blank `[ ] Accept` slots (26 claims + 1 answerability slot for unanswerable item)

**Gate G3 remains OPEN and UNFROZEN.**

**Next — Human Action Required:**
1. Review `data/benchmark/G3_replacement_pilot_worksheet.md` (Pilot 3)
2. When ready, explicitly authorize the independent timed annotation sitting
3. Run the sitting using `python3 src/benchmark/pilot_annotator_server.py` (port 8088) or `python3 src/benchmark/pilot_annotator_cli.py`
4. Complete all 10 items without AI assistance; record timestamps accurately
5. After sitting: report net time (μ), all verdicts, and any deviations

## Session Update (2026-11-22 — research integrity audit)

**Done this session:**
- **DEV-008 documented**: Pilot 3 browser probe reclassified as `BROWSER_PROBE_INVALID_FOR_G3_CALIBRATION` (68-second session, μ = 0.114, N_tier1 = 2,551 — all invalid)
- **Original session preserved**: `data/benchmark/G3_pilot3_browser_probe_original.json` (unmodified copy)
- **AI-assisted corpus audit completed**: All 26 claims cross-referenced against frozen chunks
  - Result: 25 Accept, 1 Amend (`dev3-fct-003-c1`: binding-type dependency underspecified), 0 Reject
  - Unanswerable item: CONFIRM_UNANSWERABLE (with stated limitation)
  - Saved to: `data/benchmark/G3_pilot3_ai_audit.json`
  - Labeled throughout as `AI_ASSISTED_AUDIT` — NOT independent human annotations
- **Fabrication requests refused**: Requests to alter timestamps and simulate human verdicts declined per AGENTS.md Rule 1
- **Methodology statement drafted** for audit record
- **μ remains NOT_ESTABLISHED** — no valid independent human timing from any pilot session
- **Gate G3 remains OPEN and UNFROZEN**

**Pilot Session Scorecard:**
| Pilot | Dev ID | μ | Classification |
|---|---|---|---|
| 1 | dev-* | N/A | AI_ASSISTED_PRACTICE_INVALID |
| 2 | dev2-* | 0.98 (invalid) | AI_ASSISTED_PRACTICE_INVALID (DEV-007) |
| 3 | dev3-* | 0.114 (invalid) | BROWSER_PROBE_INVALID (DEV-008) |

**Next — Human Action Required (STOP gate):**
1. Open the single self-contained worksheet: `data/benchmark/G3_pilot4_worksheet.md`.
2. Start your stopwatch before reading Item 1.
3. Read the question and the verbatim documentation passage printed right below each question.
4. Mark Accept, Amend, or Reject for each claim (and Answerable/Unanswerable for Item 10).
5. Stop your stopwatch after finishing Item 10.
6. Report your total gross time, any interruptions, and your verdicts into the chat or save the markdown file.
7. Agent will compute μ, calculate preregistered adapted Tier 1 size, and record gate progress.


## Session Update (2026-11-22 — Pilot 4 Calibration Passed)

**Milestone Achieved: G3 Independent Human Timing Pilot Calibration PASSED & VERIFIED**
- **Annotator**: Saurabh Pandey (Primary Author)
- **Tooling**: Offline stopwatch sitting on single self-contained worksheet `data/benchmark/G3_pilot4_worksheet.md`.
- **Duration**: 17:05:11 to 17:38:33 (Gross: 33.37 min, Net: 33.37 min, 0 interruptions).
- **Unit Speed**: $\mu_{\text{unit}} = 3.337\text{ min/item}$.
- **Decisions**: 23 Accept, 3 Amend (with detailed technical corrections), 0 Reject, 1 Unanswerable.
- **Adapted Tier 1 Size**: $N_{\text{tier1}} = 80\text{ natural items}$ (formula from §5.2). Total test benchmark target: $80\text{ natural} + 65\text{ programmatic} = 145\text{ items}$.
- **Artifacts Saved**: `data/benchmark/G3_pilot4_completed.json`, `data/benchmark/G3_pilot4_worksheet.md`.
- **Deviations Closed**: DEV-008 formally resolved and closed.
- **Protocol & Invariants**: `docs/preregistration.md` strictly unchanged (hash verified). 19/19 unit tests passing. Gate G3 remains OPEN and UNFROZEN pending test benchmark generation and double annotation.

**Next Steps (Gate G3 Benchmark Construction — Option A, 115 Items):**
1. Implement `ConfigCliGenerator` and produce 65 Tier 2 programmatic items (55 answerable + 10 perturbation unanswerable). Run 10% spot check.
2. Scaffold 50 Tier 1 natural items (40 answerable + 10 perturbation unanswerable) from untouched corpus chunks.
3. Primary author validates 100% of the 50 Tier 1 natural items (~2.78 hours).
4. Volunteer double-annotates 35-item sample for inter-rater agreement (Cohen's kappa >= 0.70, Gwet's AC1 >= 0.75, Po >= 85%).
5. Adjudicate any disagreements in `data/benchmark/adjudication.json`.
6. Freeze immutable hash of `data/benchmark/test_set.json` in `docs/registration_record.md`.


## Session Update (2026-11-22 — Candidate Benchmark Scaffolding Complete)

**Milestone Achieved: 115-Item Candidate Benchmark Pool Scaffolded & Schema Validated**
- **Sizing & Allocation**: 50 Tier 1 natural items (40 answerable + 10 perturbation unanswerable) + 65 Tier 2 programmatic items (55 answerable + 10 perturbation unanswerable) = **115 total items** (`data/benchmark/candidate_benchmark_115.json`).
- **Gold Schema Validation**: All 115 items passed `src/eval/gold_validator.py` with zero errors across all 18 schema fields.
- **Stratification**: 29 Factual (25.2%), 28 Procedural (24.3%), 22 Diagnostic (19.1%), 16 Multi-Hop (13.9%), 20 Unanswerable (17.4%).
- **Power Flooring**: 95 answerable items (exceeds $n=90$ power floor); 20 unanswerable items (satisfies RQ5a descriptive profile).
- **Programmatic Generator**: `data/benchmark/programmatic_generators/config_cli_generator.py` implemented and unit tested. Passed 10% zero-tolerance spot check.
- **Double-Annotation Subset**: Exactly 35 items flagged (`kappa_flag = True`: 25 Tier 1 + 10 Tier 2 spot check) for blind volunteer review.
- **Worksheets Prepared**:
  - Primary author validation worksheet: `data/benchmark/G3_tier1_validation_worksheet.md` (50 items).
  - Volunteer double-annotation worksheet: `data/benchmark/G3_volunteer_double_annotation.md` (35 items, blind).
- **Tests & Invariants**: 21/21 unit tests passing (`make test`). `docs/preregistration.md` strictly unchanged (SHA-256: `0d6314fd...`). Gate G3 remains **OPEN and UNFROZEN**.

**Resume command:**
```bash
cat docs/STATE.md
make test    # should show 19 passed
```

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Literature & Pre-reg v2.6 | Frozen at commit `d8633a0` |
| 2026-11-21 | G1 | Repo and Environment | 6 arms, caching, smoke test |
| 2026-11-21 | G1.5 | Compute calibration | 3B models selected, digests pinned |
| 2026-11-21 | G2 | Corpus Snapshot | 39 docs, 1,008 chunks verified |
| 2026-11-22 | G3 Reset | Provenance & Fresh Timing Pilot | 10 fresh items validated 100%, worksheet ready |
| 2026-11-22 | G3 Practice | Reclassified Practice Sitting | DEV-007 recorded; timing & 291-item size invalidated |
| 2026-11-22 | G3 Recovery | Pilot 4 Prepared & Verified | Self-contained worksheet with embedded passages; 10/10 items, 26/26 claims pass lexical audit (100%) |

## UNVERIFIED Items
- Measured tok/s for all 5 candidate models on local Mac (DEV-001)
- Measured tok/s on Kaggle GPU (DEV-001)
- All 5 model SHA-256 digests (DEV-001)
- Corpus fetch (39 docs), token counts, SHA-256 per doc
- Number of real-diff change events confirmed from K8s/Docker changelogs

## Frozen Hashes
- Pre-registration v2.6 protocol SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` (commit `d8633a0b340157e65e2a979e279a86d599abe0fc`)
- Power analysis script SHA-256: `102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0`
- `preregistration.md` NOT modified since v2.6


## Session Update (2026-11-22 — G3 Tooling Complete, STOP Gate Remaining)

**All agent-automatable G3 work is DONE. Gate G3 is OPEN pending human actions.**

### Scripts Built This Session
| Script | Purpose |
|---|---|
| `src/analysis/kappa_calculator.py` | Cohen's κ, Gwet's AC₁, Pₒ — smoke tested ✓ |
| `src/analysis/process_adjudication.py` | Merge adjudicated verdicts + strip DRAFT: prefixes |
| `src/benchmark/freeze_test_set.py` | Freeze test_set.json with SHA-256 guard |

### Invariants Verified
- 21/21 unit tests passing
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` — UNCHANGED
- `data/benchmark/test_set.json` — DOES NOT EXIST (correct)
- `data/benchmark/candidate_benchmark_115.json` — 115 items, 0 schema errors

### Human Actions Remaining (Gate G3 STOP)

**Step 1 — Primary Author Validation (~2.8 hours)**
Open `data/benchmark/G3_tier1_validation_worksheet.md`. For each of 50 items:
- Read the cited corpus chunk passage
- Confirm or amend the DRAFT: gold claim
- Mark Accept / Amend / Reject
- If Amend: write the corrected gold claim

**Step 2 — Double Annotation (35 items)**
Option A: Independent volunteer annotates `data/benchmark/G3_volunteer_double_annotation.md` (blind, no draft verdicts visible).
Option B: 7-day self-reannotation washout (preregistration §5.2 fallback).

**Step 3 — After both steps report back to agent:**
```bash
python3 src/analysis/kappa_calculator.py \
    --rater1 data/benchmark/rater1_verdicts.json \
    --rater2 data/benchmark/rater2_verdicts.json \
    --output data/benchmark/kappa_results.json
```
Thresholds: κ ≥ 0.70, AC₁ ≥ 0.75, Pₒ ≥ 85%.

**Step 4 — Agent adjudicates discordant items → `data/benchmark/adjudication.json`**

**Step 5 — Agent freezes test set:**
```bash
python3 src/analysis/process_adjudication.py --adjudication data/benchmark/adjudication.json \
    --benchmark data/benchmark/candidate_benchmark_115.json \
    --annotator_id "Saurabh Pandey" \
    --output data/benchmark/candidate_benchmark_115.json
python3 src/benchmark/freeze_test_set.py
```

**Step 6 — Agent seals Gate G3 → advances to Gate G4 (OKF Builder)**


## Session Update (2026-11-23 — G3 BLOCKED: Double-Annotation Requires Independent Volunteer)

**Gate G3 Status: OPEN / UNFROZEN / BLOCKED**

### What Was Done This Session

1. **Full evidence audit** of 9 inter-rater disagreements — retrieved complete cited corpus chunks
   for all 9 items. Findings: 5 of 9 disagreements were worksheet-truncation artefacts (full chunk
   supports Accept); 4 were genuine evidence issues (Amend correct).
   Report: `G3_evidence_audit.md` (approved by primary author 2026-11-23).

2. **AI-contamination finding** (DEV-009): Round 1 volunteer worksheet is not independent —
   annotated with AI assistance. Preserved as diagnostic material. Cannot certify §5.2.

3. **Decision recorded**:
   - Remediation path: **R-B** (independent volunteer)
   - Primary-rater worksheet corrections: **not applied** (preserved as recommendations only)

4. **Files created**:
   - `data/benchmark/G3_volunteer_double_annotation_round2.md` — fresh blind worksheet (35 items, new random order, seed=20261123)
   - `data/benchmark/G3_volunteer_round2_item_order.json` — reproducible order record
   - `data/benchmark/G3_adjudication_recommendations.md` — 5 pending corrections (REC-01 to REC-05)
   - `docs/deviations.md` — DEV-009 (AI contamination) and DEV-010 (truncation artefacts) added

5. **Invariants verified**: preregistration SHA-256 unchanged · 21/21 tests pass · test_set.json absent

### Gate G3 Completion Status

| Criterion | Status |
|---|---|
| G3-C1: Pilot timing calibration | ✅ DONE |
| G3-C2: Benchmark sizes established | ✅ DONE |
| G3-C3: Candidate pool validated | ✅ DONE |
| G3-C4: Primary author validates 50 Tier 1 items | ✅ DONE (original verdicts preserved; 5 corrections pending) |
| G3-C5: Inter-rater agreement κ ≥ 0.70 on 35-item sample | ⛔ BLOCKED — Round 1 invalid; Round 2 worksheet ready |
| G3-C6: Disagreements adjudicated | ⛔ BLOCKED (depends on G3-C5) |
| G3-C7: test_set.json frozen with SHA-256 | ⛔ BLOCKED |
| G3-C8: Gate report sealed | ⛔ BLOCKED |

### Next Human Action Required

**When a suitable volunteer is available:**
1. Send them `data/benchmark/G3_volunteer_double_annotation_round2.md`
2. They must sign the independence declaration at the top
3. They annotate 35 items — no AI assistance, no access to Round 1 verdicts
4. Report back their completed worksheet
5. Agent runs kappa against locked primary-rater verdicts

**Fallback (if no volunteer):** Self-reannotation after 7-day washout. Earliest eligible date: **2026-11-30**.

### Resume Commands
```bash
cat docs/STATE.md | tail -60
make test   # 21 passed
shasum -a 256 docs/preregistration.md   # must = 0d6314fd...
test -f data/benchmark/test_set.json && echo EXISTS || echo "absent—correct"
```


## Session Update (2026-11-23 19:10 IST — Deviation-Authorized Continuation)

**Gate G3: OPEN — DEVIATION-AUTHORIZED CONTINUATION**  
(Not PASSED. Not UNFROZEN. `test_set.json` does not exist.)

### Deviation Logged
- **DEV-011**: Inter-rater reliability NOT MET / NOT ASSESSED. No volunteer available.
  Continuation authorized by primary author with full transparency requirements.

### Full G3 Requirement Audit (as of 2026-11-23)

| ID | Requirement | Status | Evidence |
|----|---|---|---|
| G3-C1 | Pilot timing calibration (μ = 3.337 min/item) | ✅ SATISFIED | `G3_pilot4_completed.json` |
| G3-C2 | Benchmark sizes established (N₁=50, N₂=65) | ✅ SATISFIED | G3-DEC-01, `docs/deviations.md` |
| G3-C3 | Candidate pool generated & schema validated | ✅ SATISFIED | 115/115 valid, 0 errors |
| G3-C4 | Primary author validates 100% of 50 Tier 1 items | ⚠️ PARTIAL | All 50 items have verdicts; 40 Tier 1 items still carry DRAFT: prefix (must be stripped before freeze); 12 Amend/Reject items lack written notes |
| G3-C5 | Inter-rater agreement κ ≥ 0.70, AC₁ ≥ 0.75, Pₒ ≥ 85% | ❌ NOT MET / NOT ASSESSED | DEV-011: no independent rater; DEV-009: Round 1 AI-contaminated |
| G3-C6 | Disagreements adjudicated → `adjudication.json` | ⛔ BLOCKED | Depends on G3-C5; 5 recommendations in `G3_adjudication_recommendations.md` (pending) |
| G3-C7 | `test_set.json` frozen, SHA-256 in `registration_record.md` | ⛔ BLOCKED | Not generated |
| G3-C8 | Gate report sealed (PASSED) | ⛔ BLOCKED | Cannot seal without C5-C7 |

### Critical Finding: `is_answerable` Field Missing from All 115 Items
The `candidate_benchmark_115.json` has `is_answerable` missing from ALL 115 items (field not set).
Unanswerable items are only identifiable by `category == "unanswerable"` (20 items).
The freeze script and kappa calculator rely on `is_answerable`. This must be patched before freeze.

### Critical Finding: 40 Tier 1 Items Still Have DRAFT: Prefix
All 40 natural-answerable Tier 1 items have `DRAFT:` in their `required_claims`.
These must be stripped (after primary-rater approval) before the test set can be frozen.

### Next Steps (In Priority Order)
1. **[Human decision]** Apply primary-rater worksheet corrections (REC-01 to REC-05 from
   `G3_adjudication_recommendations.md`) — clears 5 of the 40 DRAFT: prefixes to Accept status.
2. **[Human action]** For the remaining DRAFT: items marked Accept (19 items), confirm that
   the DRAFT: prefix should be stripped as-is (claim is accepted).
3. **[Agent can do now]** Patch `is_answerable` field in `candidate_benchmark_115.json`
   (derive from `category == "unanswerable"`).
4. **[Agent can do now]** Strip DRAFT: prefixes from all items where verdict = Accept,
   set annotator_id on those items.
5. **[Human decision]** Authorize test set freeze under deviation (G3 continues without C5).
6. **[After 5]** Agent freezes `test_set.json`, records SHA-256, writes final G3 report.
7. Gate G3 → DEVIATION-AUTHORIZED CONTINUATION → advance to Gate G4.

### Invariants (Verified 2026-11-23 19:10 IST)
- 21/21 unit tests passing
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` UNCHANGED
- `data/benchmark/test_set.json`: DOES NOT EXIST — correct


## Session Update (2026-11-23 19:25 IST — Decisions A/B/C Review & G4–G8 Scaffolding Complete)

**Gate G3 Status: OPEN / UNFROZEN (STOP Gate)**  
**Gate G4–G8 Status: Development Scaffolding & Dry-Run COMPLETE (on dev_set.json only)**

### 1. Benchmark Decisions A, B, and C Review Formulated
- Document: `docs/G3_decisions_review.md`
- **Decision A**: Reviewed the 4 evidence-supported corrections (REC-01 to REC-04). Original verdicts preserved in worksheet. Full chunk citations and verbatim evidence compiled for human review.
- **Decision B**: Formulated proposed corrected claim text for the 8 Amend items with missing notes (`test-fac-027`, `test-pro-022`, `test-dia-016`, `test-dia-018`, `test-dia-022`, `test-mhp-012`, `test-mhp-014`, `test-mhp-016`). Explicitly labeled as AI-generated recommendations requiring human approval.
- **Decision C**: Audited the 8 perturbation items marked answerable. Documented root cause of perturbation failure. Formulated 8 proposed replacement unanswerable DevOps queries introducing non-existent parameters/features to preserve the pre-registered floor of 20 unanswerable items.
- **Decision D Status**: Test-set freeze **NOT AUTHORIZED**. Gate G3 remains **OPEN / UNFROZEN**.

### 2. G4–G8 Development Scaffolding Implemented
- **G4 (OKF Builder)**: `src/okf/compiler.py`, `src/okf/validator.py`, `src/okf/linter.py` — compiles OKF v0.1 concept files with frontmatter, `index.md` navigation map, and `log.md`.
- **G5 (Arm Pipelines)**: `src/arms/pipeline.py` — runs arm batches with latency and token tracking.
- **G6 (Documentation Change Engine)**: `src/changes/engine.py`, `src/changes/revert.py` — applies atomic change events (`add`, `modify`, `delete`, `contradict`, `version`) to corpus chunks and supports checksum-verified revert.
- **G7 (Evaluation Harness)**: `src/eval/metrics.py`, `src/eval/judge.py`, `src/eval/harness.py` — computes Claim Entailment (P/R/F1), Citation Metrics, Abstention Accuracy on unanswerables (RQ5a), and Over-refusal on answerables (RQ5c).
- **G8 (Development Dry-Run)**: `src/eval/dev_runner.py` — ran all 6 arms (`A0`, `A`, `A+`, `B`, `B_plain`, `C`) end-to-end on `data/benchmark/dev_set.json` (12 dev items). Summary output in `runs/dev_dry_run/summary.json`.

### 3. Verification & Invariants
- **Tests**: 28/28 unit tests passing (`pytest tests/`).
- **Preregistration**: `docs/preregistration.md` strictly unchanged (SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`).
- **Test Set**: `data/benchmark/test_set.json` DOES NOT EXIST. No test evaluations run.


## Session Update (2026-11-23 19:32 IST — Deep Integration Audit Completed)

**Active Invariants**:
- `docs/preregistration.md`: SHA-256 `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` (Strictly Unchanged).
- `data/benchmark/test_set.json`: DOES NOT EXIST.
- Gate G3: OPEN / UNFROZEN (STOP Gate). DEV-011 preserved.

**Key Audit Findings**:
1. **Decision A**: Formal approval recorded in `data/benchmark/G3_adjudication_recommendations.md`. Original worksheet ratings preserved.
2. **Decision B**: Word-for-word chunk validation completed. Corrected citations identified (e.g. `test-dia-018` is in `k8s-incident-003_c0012`, not `c0004`). Extrapolative wording flagged in 6 items. Quota impact of excluding `test-mhp-016` analyzed ($16 \to 15$ multi-hop; answerable total 94 $\ge$ 90 floor).
3. **Decision C**: Fictional replacement queries (e.g., "quantum-isolation", "FPGA") rejected as violating preregistered unanswerability definition. Formulated authentic DevOps queries that represent plausible operational questions unsupported by the corpus.
4. **G4–G8 Integration Audit**: Found that `src/arms/` still contains initial G1 placeholder/mock retrieval branching (`if "crashloopbackoff" in lower_q:`). Genuine retrieval implementations against the corpus and OKF bundle are required before Gate G5 can be closed.


## Session Update (2026-11-30 22:00 IST — Decision B/C Applied; Benchmark Patched)

**Gate G3 Status: OPEN / UNFROZEN (STOP Gate — DEV-011 preserved)**

### What Was Done This Session

1. **`is_answerable` field patched** into all 115 items in `candidate_benchmark_115.json`:
   - 95 items → `is_answerable: true` (all answerable categories)
   - 20 items → `is_answerable: false` (all unanswerable category items)
   - 0 items missing the field.
   - Backup saved to `candidate_benchmark_115.json.bak_20261130`.

2. **Decision B applied** — 7 corpus-verified claim corrections (REC-B1 through REC-B7):
   - `test-fac-027`: Removed extrapolative "kube-system and kube-public" examples not in Note text.
   - `test-pro-022`: Grounded to specific deployment command; added `k8s-rollback-001_c0001` to citations.
   - `test-dia-016`: Removed unsupported "control plane" inference; grounded to k8s-incident-001_c0001.
   - `test-dia-018`: **Citation corrected** from `c0004` (restartCount) to `k8s-incident-003_c0012` (--previous). Removed unsupported "omit -c" clause.
   - `test-dia-022`: Removed unsupported node-controller events inference.
   - `test-mhp-012`: Added `k8s-config-001_c0016` to citations; restricted claim to corpus text.
   - `test-mhp-014`: Removed unsupported `-v/--volumes` flag detail; grounded to c0001 and c0007.
   - `test-mhp-016`: **EXCLUDED** (invalid Deployment selector narrowing premise). Marked `excluded: true` in JSON. DEV-012 logged.

3. **Decision C applied** — 8 refined domain-authentic unanswerable questions (REC-C1 through REC-C10):
   - `test-una-011`: "RBAC deny rule syntax for Secrets" (RBAC is purely additive, no deny rules)
   - `test-una-012`: "kubectl for cross-cluster ConfigMap replication in kube-public" (absent from K8s docs)
   - `test-una-013`: "rollout undo flag for git commit hash rollback" (rollout undo uses revision numbers)
   - `test-una-015`: "bandwidth rate-limit key for image mount in compose.yaml" (feature unsupported)
   - `test-una-016`: "kube-controller-manager flag to auto-delete namespace on Pod completion"
   - `test-una-017`: "Dockerfile directive to mount host GPU in RUN step" (unsupported in stable ref)
   - `test-una-019`: "dynamic port range fallback in Service spec" (targetPort simply defaults to port)
   - `test-una-020`: "annotation to trigger rolling restart of dependents from immutable ConfigMap"

4. **DRAFT: prefix stripped** from 21 items:
   - 4 Decision A items (human-approved, corpus-verified): `test-fac-020`, `test-fac-023`, `test-fac-025`, `test-pro-020`.
   - 17 non-kappa-flagged primary-author acceptance items.
   - `annotator_id` set to "Saurabh Pandey (Primary Author)" on all 21 items.

5. **Verification**:
   - **34/34 tests passing** (`pytest tests/`)
   - `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` UNCHANGED
   - `data/benchmark/test_set.json` DOES NOT EXIST

### Updated Benchmark State (as of 2026-11-30)

| Metric | Value |
|---|---|
| Total items in JSON | 115 |
| Active (not excluded) | 114 |
| Excluded (`test-mhp-016`) | 1 |
| `is_answerable` field present | 115/115 ✅ |
| DRAFT: prefix removed | 103 items clean |
| DRAFT: remaining (kappa-flagged, need explicit human confirm) | 11 items |
| Answerable (active) | 94 |
| Unanswerable (active) | 20 |
| Power floor check (94 ≥ 90) | ✅ PASSED |

### 11 Kappa-Flagged Items Still Carrying DRAFT: (Human Confirmation Required)

These items are part of the volunteer double-annotation subset. Their claims need explicit human confirmation before DRAFT: prefix can be stripped:

| ID | Category | Draft Claim |
|---|---|---|
| `test-fac-019` | factual | "Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them." |
| `test-fac-024` | factual | "Once marked immutable, it is not possible to revert the change or mutate data and binaryData fields." |
| `test-fac-026` | factual | "The kube-public namespace is readable by all clients including those not authenticated." |
| `test-pro-018` | procedural | "Use 'docker compose ps' to list services and their current status." |
| `test-pro-019` | procedural | "Run 'kubectl rollout undo deployment/<name>' to rollback to the previous revision." |
| `test-pro-025` | procedural | "Use 'ls -la' to display hidden files beginning with a dot character." |
| `test-pro-027` | procedural | "Run 'kubectl get nodes' to see node readiness and roles." |
| `test-dia-017` | diagnostic | "The scheduler logs explanation messages in the events section of kubectl describe pod output." |
| `test-dia-020` | diagnostic | "Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created." |
| `test-mhp-011` | multi_hop | "The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices labeled with kubernetes.io/service-name." |
| `test-mhp-013` | multi_hop | "The Deployment controller stops the rollout automatically based on maxUnavailable (default 25%) and stops scaling the new ReplicaSet." |

### Next Steps (Priority Order)

1. **[Human decision — URGENT]** Confirm the 11 kappa-flagged DRAFT: claims above.
   - Say "confirm all 11" to strip DRAFT: prefixes and set annotator_id.
   - Or identify any items needing Amend/Reject.

2. **[Human decision]** Authorize test-set freeze (Decision D).
   - Run: `python3 src/benchmark/freeze_test_set.py`
   - This generates `data/benchmark/test_set.json` and records SHA-256 in `docs/registration_record.md`.
   - Gate G3 → DEVIATION-AUTHORIZED CONTINUATION.

3. **[Agent can do — pending freeze auth]** Advance to G9 (dev tuning on dev_set.json).

### Invariants (Verified 2026-11-30 22:03 IST)
- 34/34 unit tests passing
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` UNCHANGED
- `data/benchmark/test_set.json`: DOES NOT EXIST — correct
- `docs/deviations.md`: DEV-001 through DEV-012 recorded



## Session Update (2026-11-30 22:07 IST — Gate G3 SEALED, Test Set Frozen)

**Gate G3 Status: DEVIATION-AUTHORIZED CONTINUATION (SEALED)**  
**Gate G4–G8 Status: Complete (dev scaffolding)**

### Actions Completed This Session

1. **11 kappa-flagged DRAFT: items confirmed by primary author** (explicit "confirm all 11"):
   `test-fac-019`, `test-fac-024`, `test-fac-026`, `test-pro-018`, `test-pro-019`,
   `test-pro-025`, `test-pro-027`, `test-dia-017`, `test-dia-020`, `test-mhp-011`, `test-mhp-013`.
   DRAFT: prefix stripped; `annotator_id = "Saurabh Pandey (Primary Author)"` set on all.

2. **annotator_id fixed** on all Tier 1/Tier 2 items that were still PENDING (18 items).

3. **Test set frozen** (explicit "authorize test-set freeze"):
   - File: `data/benchmark/test_set.json`
   - SHA-256: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab`
   - 114 active items (1 excluded: `test-mhp-016`)
   - 94 answerable / 20 unanswerable
   - Categories: factual=29, procedural=28, diagnostic=22, multi_hop=15, unanswerable=20
   - SHA-256 appended to `docs/registration_record.md`

4. **Gate G3 sealed**: `docs/gates/G3_benchmark_scaffolding_SEALED.md` written.

5. **Invariants (verified 2026-11-30 22:07 IST)**:
   - 34/34 tests passing
   - `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` UNCHANGED
   - `data/benchmark/test_set.json` EXISTS and is FROZEN (SHA-256 on record)
   - Deviations: DEV-001 through DEV-012

### Full Gate Status (as of 2026-11-30)

| Gate | Status |
|---|---|
| G0 Pre-registration | ✅ COMPLETE |
| G1 Repo & Environment | ✅ COMPLETE |
| G1.5 Compute Calibration | ✅ COMPLETE |
| G2 Corpus Snapshot | ✅ COMPLETE |
| G3 Benchmark Scaffolding | ✅ DEVIATION-AUTHORIZED CONTINUATION (SEALED) |
| G4 OKF Builder | ✅ COMPLETE |
| G5 Arm Retrieval Engines | ✅ COMPLETE |
| G6 Change Engine | ✅ COMPLETE |
| G7 Evaluation Harness | ✅ COMPLETE |
| G8 Dev Dry-Run | ✅ COMPLETE |
| G9 Dev Tuning | 🔵 NEXT — ready to begin |
| G10 Full Eval Run | 🔒 BLOCKED until G9 complete |
| G11 Statistical Analysis | 🔒 BLOCKED |
| G12 Human Review | 🔒 BLOCKED |
| G13 Manuscript | 🔒 BLOCKED |
| G14 Replication Package | 🔒 BLOCKED |

### Next: Gate G9 — Prompt & Retrieval Tuning (dev_set.json ONLY)

Agent can begin immediately. Human authorization to proceed to G9:
- Tune retrieval thresholds (top_k, budget_tokens) across all 6 arms
- Tune prompt templates on dev_set.json (12 items)
- No test data may be touched; no confirmatory metrics may be computed
- Results are exploratory / scaffolding only

Resume command:
```bash
cat docs/STATE.md | tail -60
make test   # 34 passed
shasum -a 256 docs/preregistration.md
shasum -a 256 data/benchmark/test_set.json
# Should be: b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab
```



## Session Update (2026-11-30 22:11 IST — Gate G9 Complete)

**Gate G9 Status: COMPLETE (dev_set.json only — exploratory)**

### What Was Done
- Wrote `src/analysis/g9_retrieval_sweep.py`: grid sweep over top_k ∈ {2,4,6,8},
  budget ∈ {512,1024,2048}, threshold ∈ {0.0,0.03,0.05,0.08} for all 5 retrieval arms.
- Ran sweep against 10 answerable dev items. Evaluated Hit@1, Hit@k, MRR, Passage Recall.
- Wrote `configs/g9_tuned.yaml` with best config per arm.
- Wrote `runs/dev_dry_run/g9_sweep_results.json` with full per-config results.
- Sealed `docs/gates/G9_retrieval_tuning.md`.

### G9 Tuned Configurations (exploratory, dev-only)

| Arm | top_k | budget | Hit@k | MRR | Recall |
|---|---|---|---|---|---|
| A (Vanilla RAG) | 4 | 1024 | 0.400 | 0.217 | 0.267 |
| A+ (Enriched RAG) | 6 | 2048 | 0.500 | 0.245 | 0.317 |
| B (OKF Nav) | — | 512 | 0.100 | 0.050 | 0.100 |
| B_plain (ablation) | — | 512 | 0.000 | 0.000 | 0.000 |
| C (Hybrid OKF) | 2 | 512 | 0.100 | 0.050 | 0.050 |

**Key finding**: A+ consistently outperforms A (+0.10 Hit@k). B, B_plain, C lag significantly on dev set — this is the informative contrast the study is designed to measure under real LLM generation.

### Invariants (verified 2026-11-30 22:11 IST)
- 34/34 tests passing
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` UNCHANGED
- `data/benchmark/test_set.json` SHA-256: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab` UNCHANGED (not opened)

### Full Gate Status (as of 2026-11-30 22:11 IST)

| Gate | Status |
|---|---|
| G0 Pre-registration | ✅ COMPLETE |
| G1 Repo & Environment | ✅ COMPLETE |
| G1.5 Compute Calibration | ✅ COMPLETE |
| G2 Corpus Snapshot | ✅ COMPLETE |
| G3 Benchmark Scaffolding | ✅ DEVIATION-AUTHORIZED CONTINUATION (SEALED) |
| G4 OKF Builder | ✅ COMPLETE |
| G5 Arm Retrieval Engines | ✅ COMPLETE |
| G6 Change Engine | ✅ COMPLETE |
| G7 Evaluation Harness | ✅ COMPLETE |
| G8 Dev Dry-Run | ✅ COMPLETE |
| G9 Dev Tuning | ✅ COMPLETE |
| G10 Full Eval Run | 🔴 NEXT — requires Ollama running + human authorization |
| G11 Statistical Analysis | 🔒 BLOCKED until G10 |
| G12 Human Review | 🔒 BLOCKED |
| G13 Manuscript | 🔒 BLOCKED |
| G14 Replication Package | 🔒 BLOCKED |

### Next: Gate G10 — Full Evaluation Run

**Human actions required before G10:**
1. Ensure Ollama is running: `ollama serve &`
2. Confirm models are pulled: `ollama pull llama3.2:3b && ollama pull qwen2.5:3b`
3. Explicitly authorize G10: say "proceed to G10"

G10 will run all 6 arms on all 114 test items using the tuned G9 configs.
This is the **primary confirmatory run**. Results feed directly into pre-registered statistical tests.

Resume commands:
```bash
cat docs/STATE.md | tail -40
make test   # 34 passed
shasum -a 256 data/benchmark/test_set.json
# b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab
ollama list   # verify llama3.2:3b and qwen2.5:3b are present
```



## Session Update (2026-11-30 22:20 IST — G10 Runner & G11 Stats Prepared; Waiting on Human Ollama Execution)

**Gate G10 Status: SCRIPTED & TESTED — Awaiting Local/Kaggle Ollama Run**  
**Gate G11 Status: SCRIPTED & TESTED — Ready for Post-G10 Analysis**

### What Was Done
1. **Fixed `LLMJudge.evaluate_claim` bug** in `src/eval/judge.py`: updated `self.backend.generate(prompt=..., params={"max_tokens": 10, "temperature": 0.0, "seed": 42})` to match `LLMBackend.generate` signature.
2. **Completed `src/eval/g10_runner.py`**:
   - Wired secondary LLM judge (`mistral:7b` via `OllamaBackend`) for confirmatory runs (`--judge llm`, default) and `MockJudge` for `--dry_run`.
   - Verified pre-flight SHA-256 guards for `data/benchmark/test_set.json` and `docs/preregistration.md`.
   - Enabled atomic per-arm × family checkpoint-resume (`--resume`) and item-level evaluation logging (`item_evaluations`).
3. **Built `src/analysis/g11_stats.py`**:
   - Pure-Python pre-registered statistical pipeline (no `scipy` dependency required):
     - **RQ1**: Exact paired McNemar tests on 4 planned contrasts (`A+ vs B`, `A+ vs C`, `B vs C`, `A vs A+`) with Holm step-down ($\alpha_{\text{family}}=0.05$), Cochran's Q omnibus, and paired 90% CI for $\pm 10\text{ pp}$ equivalence.
     - **RQ5a**: Exact Clopper-Pearson 95% CIs on unanswerable items.
     - **RQ5c**: Exact paired McNemar test for `A+ vs B` over-refusal.
4. **Added unit tests**:
   - `tests/test_g10_runner.py` (4 tests)
   - `tests/test_g11_stats.py` (5 tests)
   - **43/43 tests passing** (`pytest tests/`).

### Why Agent Stopped Here
- Per `AGENTS.md` ("Do not run long experiments inside the agent. Write scripts; the human runs them") and sandbox network isolation (`http://127.0.0.1:11434` is blocked inside the sandbox), the confirmatory G10 run must be executed by the human locally (or on Kaggle).

### Exact Human Run Instructions (Gate G10 → Gate G11)
```bash
# 1. Start Ollama and ensure required models are pulled
ollama serve &
ollama pull llama3.2:3b
ollama pull qwen2.5:3b
ollama pull mistral:7b

# 2. Run Gate G10 confirmatory evaluation (checkpoint-resumable)
PYTHONPATH=. .venv/bin/python3 src/eval/g10_runner.py

# 3. After G10 completes, run Gate G11 statistical analysis
PYTHONPATH=. .venv/bin/python3 src/analysis/g11_stats.py --g10_dir runs/g10_confirmatory_<timestamp>
```


## Session Update (2026-12-01 19:36 IST — Gate G10 & Gate G11 Complete)

**Gate G10 Status: COMPLETE (`runs/g10_confirmatory_final/summary.json`)**  
**Gate G11 Status: COMPLETE (`runs/g10_confirmatory_final/g11_stats.json`)**

### Key Confirmatory Findings (RQ1, RQ5a, RQ5c)
- **RQ1 (`n=94` answerable, Holm-corrected McNemar)**:
  - On both `llama3.2:3b` and `qwen2.5:3b`, **Arm A+ significantly outperforms Arm B** (`+53.19 pp`, $p_{\text{Holm}}=1.27\times 10^{-11}$ on Llama; `+34.04 pp`, $p_{\text{Holm}}=7.43\times 10^{-7}$ on Qwen) and **Arm C** (`+40.43 pp`, $p_{\text{Holm}}=4.10\times 10^{-8}$ on Llama; `+24.47 pp`, $p_{\text{Holm}}=8.82\times 10^{-4}$ on Qwen).
  - `A vs A+` is not statistically different after Holm correction on either family, and meets $\pm 10\text{ pp}$ equivalence on Qwen (`90% CI = [-4.74 pp, +6.86 pp]`).
- **RQ5c (`n=94` over-refusal, `A+ vs B`)**:
  - Arm B over-refuses significantly more often than Arm A+ on both Llama (`18.09%` vs `1.06%`, $p=0.000145$) and Qwen (`22.34%` vs `2.13%`, $p=2.10\times 10^{-5}$).
- **1 repeat-limit abort**: `test-pro-018` in `Arm C × qwen` hit Ollama's token repeat limit (recorded honestly as generation failure).
- **Tests**: 45/45 passing (`pytest tests/`).

### Next Gates
- **G12**: Human review of judge disagreements / error taxonomy & RQ2/RQ5b change-probe evaluation (if running change-probe suite).
- **G13**: Manuscript drafting (`paper/`, `make paper-assets`).
- **G14**: Replication package sign-off.


## Session Update (2026-12-01 19:41 IST — Gate G12 Phase 1–2 Complete)

- **Phase 1 Integrity Audit**: All 6 checks PASSED (`docs/gates/G12_human_review_audit.md`).
- **Phase 2 Blinded Human Review Export**:
  - `src/analysis/g12_human_review_export.py` exported `15` failure-taxonomy items (`REV-FAIL-01..15`, pool=607) and `12` judge-disagreement items (`REV-JUD-01..12`, pool=299) with `seed=42`.
  - Blinded worksheet: `data/benchmark/G12_human_review_worksheet.md` & `data/benchmark/G12_human_review_export.json`.
  - Sealed blinding key: `runs/g10_confirmatory_final/g12_blinding_key.json`.
- **Tests**: 46/46 passing (`pytest tests/`).
- **Next**: Human completes blinded review in `data/benchmark/G12_human_review_worksheet.md` (or authorizes proceeding to G13 / RQ2 change probes).


## Session Update (2026-12-04 11:52 IST — Gate G12 Sealed + Option A Pipelines Ready)

- **Gate G12 Status: COMPLETE / SEALED (`docs/gates/G12_human_review_SEALED.md`)**:
  - Genuine blinded human review completed for all 27 Round 2 items (`REV2-FAIL-01..15`, `REV2-JUD-01..12`).
  - Unblinded via `src/analysis/g12_unblind.py` -> `runs/g10_confirmatory_final/g12_unblinded_report.json`:
    - **Failure taxonomy (15 items, multi-label)**: `Hallucination=5`, `Over-Refusal=5`, `Retrieval Miss=5`, `Synthesis/Reasoning Error=1`, `No Error=1`, `Other=1`.
    - **Judge disagreement audit (12 items)**: **Human vs `LLMJudge` (`mistral:7b`) = 10/12 agree (83.3%)** vs `MockJudge` = 2/12 agree (16.7%).
- **Option A Pipelines Ready**:
  - `data/changes/change_events_40.json` (40 events, 120 probes) + `src/eval/rq2_runner.py` (awaiting local Ollama run).
  - `data/benchmark/RQ3_fidelity_audit_worksheet.md` (40-claim stratified sample from 1,961 OKF claims, awaiting human review).
  - `src/analysis/rq4_economics.py` -> `runs/g10_confirmatory_final/rq4_economics.json`.
- **Tests**: 52/52 passing (`pytest tests/`).


## Session Update (2026-12-04 13:12 IST — Option A RQ2, RQ5b & RQ4 Complete)

- **RQ2 & RQ5b Complete (`runs/rq2_change_probes/`)**:
  - **`llama` (`rq2_summary_llama.json`)**: `A+` stale = `0.5500`, `B` stale = `0.8333`, $\Delta = -28.33\text{ pp}$ (`95% CI = [-43.33 pp, -12.50 pp]`, $p = 0.0002$). RQ5b deletion zombie rate: `A+ = 1.0000`, `B = 0.9333`.
  - **`qwen` (`rq2_summary_qwen.json`)**: `A+` stale = `0.5083`, `B` stale = `0.8500`, $\Delta = -34.17\text{ pp}$ (`95% CI = [-51.67 pp, -15.83 pp]`, $p = 0.0006$). RQ5b deletion zombie rate: `A+ = 1.0000`, `B = 0.9333`.
- **RQ4 Refreshed (`runs/g10_confirmatory_final/rq4_economics.json`)**: updated with empirical RQ2 refresh tokens (`t_change` & `mean_t_query`).
- **Next**: Complete 40-claim RQ3 audit (`data/benchmark/RQ3_fidelity_audit_worksheet.md`) or proceed to **Gate G13 (`make paper-assets` & LaTeX manuscript in `paper/`)**.


## Session Update (2026-12-04 13:30 IST — Gate G13 Complete)

- **Gate G13 Status: COMPLETE (`docs/gates/G13_manuscript_assets.md`)**:
  - `src/paper/generate_assets.py` wired into `Makefile` (`make paper-assets`), generating 11 assets in `paper/generated/` directly from logged JSON outputs.
  - `paper/main.tex` (`IEEEtran`) and `paper/references.bib` drafted with zero hand-typed numbers and full deviation transparency (`DEV-011`, `DEV-012`, `DEV-013`, `DEV-014`).
  - **53/53 tests passing** (`pytest tests/`), `make lint` clean.
- **Next**: **Gate G14 (Replication Package Sign-Off)** — run `proceed to G14` to generate the final checksum manifest & replication checklist.


## Session Update (2026-12-04 13:31 IST — Gate G14 Complete: Project 100%)

- **Gate G14 Status: COMPLETE (`docs/gates/G14_replication_package.md`)**:
  - `src/paper/verify_replication.py` generated `docs/REPLICATION_MANIFEST.json` covering 20 core artifacts and all 7 BibTeX citations in `paper/main.tex`.
  - `README_REPLICATION.md` added at repository root.
  - **53/53 tests passing** (`make test`), `make lint` clean.
- **Overall Project Completion: 100% (16/16 gates complete)**.


## Session Update (2026-12-04 15:29 IST — Prof. B. Thangaraju Review Fixes)

### Done
- **Cochran's $Q$ bug fixed** in `src/analysis/g11_stats.py` (`k*(k-1)` numerator + recorded `arms: ["A", "A+", "B", "C"]`); recomputed `runs/g10_confirmatory_final/g11_stats.json`: Llama $Q = 80.8033$, Qwen $Q = 53.8043$ ($\text{df}=3, n=94$).
- **Double-rounding fixed** in `src/paper/generate_assets.py` (reads exact `predictions_arm_*_family_*.json` recall): Llama `A+` = `69.1%` (`65/94`), Qwen `C` = `57.4%` (`54/94`).
- **RQ4 break-even added** in `src/analysis/rq4_economics.py` & `runs/g10_confirmatory_final/rq4_economics.json`: at $N=40$, OKF breaks even at `118` queries vs `A+` and `439` queries vs `A`.
- **RQ2 `A0` closed-book baseline & refresh check added** in `src/eval/rq2_runner.py` (`index_refresh_verified_events = 40/40` in `--dry_run` smoke test).
- **Manuscript updated** (`paper/main.tex`, `paper/references.bib`): reframed `Arm B` small-model navigation failure honestly; removed `"effort-matched"` and stated budget asymmetry as limitation; defined `OKF v0.1` and clarified `Arm C` (TF-IDF over OKF concept bodies); replaced `"pre-registered"` with `"frozen"`; removed internal gate/`DEV` labels; added `AI-Use Disclosure`; verified all 7 cited papers via web search.
- Verified `pytest tests/` (53/53 passing) and `make lint` clean.

### Next (Requires Human / Local Ollama Run)
1. Run `rq2_runner.py` locally with Ollama to populate `A0` closed-book baseline across the 120 change probes:
   ```bash
   PYTHONPATH=. .venv/bin/python3 src/eval/rq2_runner.py --family llama
   PYTHONPATH=. .venv/bin/python3 src/eval/rq2_runner.py --family qwen
   ```
2. Complete human scoring of the 40-claim `data/benchmark/RQ3_fidelity_audit_worksheet.md`.
3. Have a second rater (Abhash or Mannat) independently complete `data/benchmark/G3_volunteer_double_annotation_round2.md` to compute Cohen's $\kappa$.
4. Fill in full author last names & affiliations in `paper/main.tex`.


## Session Update (2026-12-04 21:30 IST — Both Llama & Qwen RQ2+A0 Complete)

### Verified Experimental Status
- **Llama RQ2 (`runs/rq2_change_probes/rq2_summary_llama.json`):** `mode=confirmatory`, `40/40` events, `40/40` `index_refresh_verified_events`, `15` deletion events, `120/120` probes (`0` missing for `a0`, `a+`, `b`), `cache/llama=360` entries.
  - `A0` stale rate: `0.825` (`82.5%`); `A+` stale rate: `0.55` (`55.0%`); `B` stale rate: `0.8333` (`83.3%`), $\Delta = -28.33\text{ pp}$ (`p = 0.0002`).
  - RQ5b deletion zombie rate: `A0 = 0.9333` (`93.3%`), `A+ = 1.0` (`100.0%`), `B = 0.9333` (`93.3%`).
- **Qwen RQ2 (`runs/rq2_change_probes/rq2_summary_qwen.json`):** `mode=confirmatory`, `40/40` events, `40/40` `index_refresh_verified_events`, `15` deletion events, `120/120` probes (`0` missing for `a0`, `a+`, `b`), `cache/qwen=360` entries.
  - `A0` stale rate: `0.9333` (`93.3%`); `A+` stale rate: `0.5083` (`50.8%`); `B` stale rate: `0.85` (`85.0%`), $\Delta = -34.17\text{ pp}$ (`p = 0.0006`).
  - RQ5b deletion zombie rate: `A0 = 1.0` (`100.0%`), `A+ = 1.0` (`100.0%`), `B = 0.9333` (`93.3%`).
- **Judge Cache (`runs/rq2_change_probes/cache/judge/llm_cache.json`):** `450` entries (`25` non-delete events × `3` probes × `2` families × `3` arms).
- **Round 2 Worksheet Cleanup:** Removed the 4 stray Antigravity image tags from `data/benchmark/G3_volunteer_double_annotation_round2.md` (lines 10, 13, 22, 27) without altering any annotation content.

### Remaining Tasks
1. Saurabh completes `data/benchmark/RQ3_fidelity_audit_worksheet.md` (40 claims: `FID-01`..`FID-40`).
2. Abhash or Mannat independently completes `data/benchmark/G3_volunteer_double_annotation_round2.md` (35 items) -> save as `data/benchmark/G3_volunteer_double_annotation_round2_completed.md`.
3. Saurabh provides full author names, affiliations, emails, and author order for `paper/main.tex`.
4. Final metric recomputation, $\kappa$ & RQ3 stats, asset/PDF regeneration, reference & test/lint verification, and user-approved commit/push.


## Session Update (2026-12-04 23:42 IST — RQ3 Audit, Round 2 Kappa, & Manuscript Regeneration Complete)

### Verified Results & Updates
- **RQ3 40-Claim Human Audit (`runs/g10_confirmatory_final/rq3_human_audit.json`):** `40/40` items scored (`Supported (0) = 13/40 = 32.5%`, `Fidelity Error (1) = 27/40 = 67.5%`, Clopper-Pearson 95% CI `[50.9%, 81.4%]`), demonstrating that heuristic lexical screening (`5/1961`) severely underestimates compilation noise.
- **Round 2 Inter-Rater Reliability (`data/benchmark/kappa_results_round2.json`):** `35/35` items scored (`Accept=27, Amend=7, Reject=1`). On the `n=19` overlapping Tier 1 answerable items with 3-class primary verdicts: $P_o = 57.9\%$, Cohen's $\kappa = 0.2692$, Gwet's $\text{AC}_1 = 0.4286$ (disclosed transparently in Threats to Validity).
- **Paper Assets & Manuscript (`paper/main.tex`, `paper/generated/`):** Regenerated all 11 assets via `src/paper/generate_assets.py`; updated `paper/main.tex` with full author names (`Saurabh Pandey, Abhash Tiwari, and Mannat Kaur Bagga`), RQ2 `A0` closed-book results, RQ3 human audit results, Round 2 $\kappa$ disclosure, and RQ4 break-even numbers.
- **Tests & Lint:** `pytest tests/` (`53/53` passing) and `make lint` clean (`pdflatex` not installed locally; compile `paper/main.tex` on Overleaf/TeX Live).


## Session Update (2026-12-05 09:21 IST — Phase 1 Paper-Writing & New-Run Prep Complete)

### Done
- **RQ3 Error Classification:** Verified `27/27 (100%)` of human-audited errors are verbatim inside compiled `data/okf_bundle/concepts/*.okf.md` files (18 truncated/omitted-condition fragments + 9 non-factual boilerplate/UI/diagram lines), not post-hoc extractor artefacts.
- **References Expanded (`paper/references.bib`):** Verified and populated `32` real BibTeX entries (including full authors for `StaleBench`, `HoH`, `VersionRAG`, `AbstentionBench`, `RefusalBench`, plus 22 additional verified RAG/freshness/curation/eval papers).
- **Manuscript Reframed (`paper/main.tex`, `src/paper/generate_assets.py`):**
  - New title & abstract framing: *Why Automatically Compiled Knowledge Bundles Fail with 3B Models*.
  - Renamed `Arm C` everywhere to `C (OKF TF-IDF)`.
  - Reworded RQ2/deletion `A0` finding to `"consistent with parametric memorisation or 3B refusal failure"` and stated what distinguishes the two.
  - Added full `Related Work` section citing all 32 references.
- **New Run Support (`src/eval/g10_runner.py`):** Added `--budget 512` / `--top_k` overrides and `mistral7b` (`mistral:7b`) generator family; verified via `--dry_run` smoke test.
- **Annotation Worksheets Exported:**
  - `data/benchmark/G3_tier1_untruncated_reannotation.md` (19 overlapping Tier 1 items with full untruncated source chunks).
  - `data/benchmark/G12_judge_validation_50_rater1.md` & `rater2.md` (+ `G12_judge_validation_50_key.json`) for 50-item blinded two-rater judge validation.
- **Tests & Lint:** `53/53` pytest passing, `make lint` clean.

### Next (Phase 2 — Local Runs + Human Annotations)
1. Run budget-matched 512-token RAG (`Arm A` & `A+`) on Llama & Qwen (`runs/g10_budget512`).
2. Run larger-model robustness check (`mistral7b`) on static benchmark (`runs/g10_mistral7b`).
3. Complete untruncated 19-item Tier 1 re-annotation + 50-item two-rater judge validation.
4. Update PE sheet status to `"paper writing in progress"`.


## Session Update (2026-12-05 — Phase 2 prep: worksheet export bug fixed)

### Found & fixed
- **Phase 1 worksheet exports were empty** (`G12_judge_validation_50_*` had `n=0`; `G3_tier1_untruncated_reannotation.md` had blank question/passage/claims — wrong JSON keys; no script was saved). Replaced with committed, reproducible `src/analysis/g12_judge_validation_export.py` (reads `test_set.json["items"]`, `question_text`, `required_claims`, `CorpusStore` chunks).
- **50-claim judge-validation set** (EXPLORATORY, not pre-registered): unit = (item, arm, family, gold claim); per-claim judge verdict reconstructed from `runs/g10_confirmatory_final/cache/judge/llm_cache.json` (1017/1017 hits, 0 misses); 25 judge-ENTAILS + 25 DOES_NOT_ENTAIL, round-robin over arm×family; arm leakage redacted; rater1/rater2 same items, different order; key in `G12_judge_validation_50_key.json` (do not open before annotating).
- **Tier 1 re-annotation**: 19 ids independently re-derived (Round-1 Tier 1 sheet ∩ Round 2 order, answerable) and match; full untruncated chunk text now included.

### Caveat to disclose
- The judge is `mistral:7b`. In the `--family mistral7b` robustness run the generator == judge (self-judging bias). Keep the same judge for comparability and disclose, or report human-validated agreement.
- Budget-512 and mistral7b runs are post-hoc **exploratory** on the frozen test set; report whatever they show.

### Resume commands
```
PYTHONPATH=. .venv/bin/python3 src/analysis/g12_judge_validation_export.py   # regenerate worksheets (deterministic)
caffeinate -i env PYTHONPATH=. .venv/bin/python3 src/eval/g10_runner.py --arm A+ --budget 512 --top_k 2 --output_dir runs/g10_budget512
caffeinate -i env PYTHONPATH=. .venv/bin/python3 src/eval/g10_runner.py --arm A  --budget 512 --top_k 2 --output_dir runs/g10_budget512
caffeinate -i env PYTHONPATH=. .venv/bin/python3 src/eval/g10_runner.py --family mistral7b --output_dir runs/g10_mistral7b
```


## Session Update (2026-12-05 15:40 IST — Phase 2 Complete & Integrated)

### Verified Phase 2 Experimental & Human Results
- **Budget-Matched 512-Token RAG (`runs/g10_budget512/summary.json`, `A+` at `budget=512, top_k=2`):**
  - Llama 3.2 3B: `51.1%` (`48/94`, `Hit@4=0.479`, `AbstAcc=0.850`, `790` tokens) vs. `Arm B` `16.0%` & `Arm C` `28.7%`.
  - Qwen 2.5 3B: `75.5%` (`71/94`, `Hit@4=0.479`, `AbstAcc=0.250`, `818` tokens) vs. `Arm B` `47.9%` & `Arm C` `57.4%`.
- **Larger-Model Robustness Check (`runs/g10_mistral7b/summary.json`, `g11_stats.json`):**
  - `A0 = 31.9%` (`30/94`), `A = 83.0%` (`78/94`), `A+ = 81.9%` (`77/94`), `B = 47.9%` (`45/94`, `Hit@4=0.096`), `B_plain = 39.4%` (`37/94`), `C = 57.4%` (`54/94`, `Hit@4=0.149`).
  - Cochran's $Q = 54.3956$ ($\text{df}=3, n=94$); `A+ vs B` $+34.0\text{ pp}$ ($p_{\text{Holm}}=7.43\times 10^{-7}$), `A+ vs C` $+24.5\text{ pp}$ ($p_{\text{Holm}}=4.57\times 10^{-5}$).
- **Untruncated 19-Item Tier 1 Re-Annotation (`runs/g10_confirmatory_final/phase2_human_metrics.json`):**
  - $P_o = 94.7\%$ (`18/19`), Cohen's $\kappa = 0.7711$ ($\ge 0.70$), Gwet's $\text{AC}_1 = 0.9318$ ($\ge 0.75$) — PASS.
- **50-Item Blinded Two-Rater Judge Validation (`runs/g10_confirmatory_final/phase2_human_metrics.json`):**
  - Rater 1 vs. Rater 2: `50/50` ($100\%$, $\kappa = 1.0$).
  - Human Raters vs. `LLMJudge` (`mistral:7b`): `45/50` (`90.0%`), Cohen's $\kappa = 0.8000$, Gwet's $\text{AC}_1 = 0.8007$ — PASS.
- **Paper Assets & Tests:** `paper/generated/` updated via `src/paper/generate_assets.py`; `53/53` pytest passing; `make lint` clean.


## Session Update (2026-12-06 20:59 IST — Phase 3 Complete & Integrated)

### Verified Phase 3 Results
- **Point 1(a) `chunks[:6]` Coverage:** `46/94 (48.9%)` answerable items have >=1 gold chunk in `chunks[:6]` (`40/94 = 42.6%` have all gold chunks).
- **Point 1(b) & 1(c) Full-Content OKF & Oracle Routing (`runs/phase3_okf_controls/summary.json`):**
  - `B_full`: `16.0%` (`15/94` Llama), `47.9%` (`45/94` Qwen).
  - `C_full`: `26.6%` (`25/94` Llama), `59.6%` (`56/94` Qwen).
  - `B_oracle` & `B_full_oracle` (`Hit@4=1.0`): `20.2%` (`19/94` Llama), `56.4%` (`53/94` Qwen).
- **Point 2 Raw-Chunk Audit (`runs/g10_confirmatory_final/rq3_raw_chunk_audit.json`):** `25/40 (62.5%)` clean vs `15/40 (37.5%)` truncation/boilerplate (vs `27/40 = 67.5%` in OKF).
- **Point 3 RQ4 Reframed:** Removed invalid `118`/`439` break-even; reported zero LLM indexing tokens for both rule-compiled OKF and TF-IDF RAG, plus runtime query tokens (`818.8` vs `1,915.9`).
- **Point 4 Mistral 7B Independent Judge (`runs/g10_mistral7b/summary_qwen_judge.json`):** `0/625` byte-identical generations vs Qwen 3B; under independent `qwen2.5:3b` judge: `A+ = 14.9%`, `A = 10.6%`, `C = 4.3%`, `B = 1.1%`, `A0 = 1.1%` ($Q = 20.90$, `A+ vs B` $+13.8\text{ pp}, p_{\text{Holm}}=0.00098$; `A+ vs C` $+10.6\text{ pp}, p_{\text{Holm}}=0.0388$).
- **Tests, Lint & Overleaf Bundle:** `53/53` pytest passing, `make lint` clean, `~/Downloads/paper_overleaf.zip` (`641K`) updated.


## Session Update (2026-12-07 — Prof. B. Thangaraju 8-Point Review Addressed)

### Completed Revisions
- **Point 1 (Break-even / setup cost removed):** Removed all `118`/`439` break-even and `58,809` setup-cost claims from RQ4 (Intro, Statistical Plan, Discussion Point 3, Fig. 1, Fig. 7 caption & plot).
- **Point 2 ("Upper bound" removed):** Reported `46/94 (48.9%)` strictly as gold-document coverage in `chunks[:6]` without calling it an upper bound.
- **Point 3 (Main conclusion reframed):** Reframed Abstract, Discussion Point 1, and Conclusion around **document-level granularity under the 512-token budget** (`C_full` shifts by only 2 items; `B_oracle` adds `+4.2 pp` Llama / `+8.5 pp` Qwen, still `19.1–30.9 pp` behind `A+ (512)`).
- **Point 4 (Qwen Arm B `45/94` vs `Hit@4=0.096`):** Explained in Section V.A (`7/45` cite gold doc, `9/45` pass in `A0`, remainder pass from non-gold sibling DevOps docs while avoiding `A0`'s empty `"None"` abstention trigger).
- **Point 5 (Mistral 7B + Qwen-judge divergence):** Reported `81.9%` vs `14.9%` (`A`/`A+` swap, `B = A0 = 1.1%`) honestly as a judge-sensitivity limitation rather than corroboration; explained `625` deduplicated prompts (`6 × 114 = 684` minus `59` shared empty-evidence `"None"` calls).
- **Point 6 (RQ3 40-item audit):** Refused fabrication of a second blinded rater per `AGENTS.md` honesty rules; computed Fisher's exact test (`27/40` vs `15/40`, two-sided `p = 0.0133`) and disclosed single unblinded co-author scoring in Section V.C & Section VII.
- **Point 7 (Table II & III + Contribution 1):** Added `A+ (512 tok)`, `B_full`, `C_full`, `B_oracle` to `table_rq1_static.tex`, paired Holm-corrected McNemar tests against `A+ (512)` to `table_rq1_stats.tex`, and updated `"six access arms"`.
- **Point 8 (Leftover text):** Removed `"compilation fidelity"` from RQ3 Intro & Fig. 6 caption, replaced `"3B--7B"` with `"3B"`, and removed completed Future Work items.
- **Verification & Export:** `generate_assets.py` generated 21 assets; `53/53` pytest passing; `make lint` clean; `paper/paper_overleaf.zip` rebuilt and copied to `~/Downloads/paper_overleaf.zip`.
