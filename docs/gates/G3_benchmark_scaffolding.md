# Gate G3 Report — Benchmark Scaffolding & Pilot Set Annotation (PROVISIONAL)

- **Gate**: G3 (Benchmark Scaffolding & Pilot Set Annotation — STOP GATE)
- **Status**: PROVISIONAL — Awaiting human pilot timing, item approval, and test-set freeze
- **Date**: 2026-11-22
- **Target Venue**: IEEE/ACM MSR 2027 candidate

> [!IMPORTANT]
> This is a STOP GATE. The human researcher must complete the 10-item calibration pilot,
> record T_pilot, and confirm the allocation table before this gate is sealed.
> The test set must NOT be frozen and evaluation must NOT begin until the human explicitly approves.

---

## 1. What Was Done

1. **Corpus Chunking** (deterministic, code-fence-safe):
   - Processed all 39 documents with pre-verification of file existence, size, SHA-256, and license.
   - Chunking parameters stored in `configs/chunking.yaml`.
   - Chunk-to-document mapping verified: 0 orphans, 0 empty chunks, 1,008 unique chunk IDs.
   - Determinism confirmed: two consecutive `--force` runs produce byte-identical output.
   - **Code fence integrity**: 0 violations (all code blocks and YAML fences kept intact).

2. **Pilot Set Verification**:
   - All 10 items confirmed in `data/benchmark/pilot_set.json` (dev set, `item_id` prefix `dev-`).
   - Near-duplicate check: 0 pairs exceed 4-gram Jaccard similarity ≥ 0.30.
   - Stratification discrepancy logged in `docs/deviations.md` (DEV-003) — see §6 below.

3. **Planning Allocation Table** produced (§2).
4. **Annotation Worksheet** produced (§4).
5. **Registration and Freeze Sequence** stated (§5).

---

## 2. Provisional Planning Allocation Table

> [!NOTE]
> This table is **PROVISIONAL**. Final Tier 1 count depends on T_pilot (measured at annotation time).
> The table targets nominally 110 items (90 answerable + 20 unanswerable) as specified in §4.1.

### 2.1 Category Allocation (Test Set — Nominal 110 Items)

Pre-registered target fractions (from `data/benchmark/schema.json`):
- Factual 25%, Procedural 25%, Diagnostic 20%, Multi-Hop 15%, Unanswerable 15%

| Category | Target % | Nominal 110 | Tier 1 Natural (Nominal) | Tier 2 Programmatic (Nominal) |
|---|---|---|---|---|
| **Factual** | 25% | 27–28 | 10–12 | 16–17 |
| **Procedural** | 25% | 27–28 | 10–12 | 16–17 |
| **Diagnostic** | 20% | 22 | 8–9 | 13–14 |
| **Multi-Hop** | 15% | 16–17 | 7–8 | 9 |
| **Unanswerable** | 15% | **20** (preregistered floor) | 10 | 10 |
| **Total** | 100% | **110** | **45–47 (↓Tier 1 provisional)** | **63–65** |

**Answerable items**: 90 (factual + procedural + diagnostic + multi_hop categories)  
**Unanswerable items**: 20 (exactly 20, per §4.1 and power analysis for RQ5a)

### 2.2 Tier 1 / Tier 2 Split by Category (Nominal at μ_unit = 5.0 min/item)

Working backwards from §5.2 adaptation rule with N_tier2 = 65:

```
H_avail = 10.0 h - 5.14 h (fixed overhead) = 4.86 h = 291.6 min
Tier 2 spot-check = 0.10 × 65 × 5.0 = 32.5 min  
Remaining for Tier 1 = 291.6 - 32.5 = 259.1 min
N_tier1 = ⌊259.1 / 5.0⌋ = 51 items (well above 30-item floor)
```

| Category | Tier 1 Natural | Tier 2 Programmatic | Total |
|---|---|---|---|
| Factual | 13 | 15 | 28 |
| Procedural | 13 | 15 | 28 |
| Diagnostic | 11 | 11 | 22 |
| Multi-Hop | 8 | 8 | 16 |
| Unanswerable (Perturbation) | 10 | 10 | **20** |
| **Sub-total** | **55** | **59** | **114** |
| *After budget trim (see note)* | **45** | **65** | **110** |

> [!NOTE]
> The final Tier 1 / Tier 2 split is determined by the adaptation rule after T_pilot is measured.
> The 55/59 above is an example at μ_unit = 5.0 min/item. If μ_unit = 5.0, actual N_tier1 = 51.
> The table will be recomputed and committed once T_pilot is known.

### 2.3 Tier 2 Programmatic Sub-Categories (Pre-planned Scaffolding)

| Sub-Category | Type | Generator | Nominal Count |
|---|---|---|---|
| Kubernetes version deprecations (flag/field removals 1.26→1.31) | Factual/Procedural | `generator_base.py` | 15 |
| Docker CLI flag deprecations (24.x→27.x) | Factual | `generator_base.py` | 10 |
| YAML config field validation (required fields missing, type errors) | Diagnostic | `generator_base.py` | 11 |
| Perturbation unanswerable (from answerable items via templates) | Unanswerable | `perturbation_generator.py` | 10 |
| Multi-hop cross-resource scenarios (scripted) | Multi-Hop | `generator_base.py` | 8 |
| Docker-Compose service config deprecations | Procedural | `generator_base.py` | 11 |
| **Total Tier 2** | | | **65** |

---

## 3. Evidence

### 3.1 Corpus Chunking

```
Chunking parameters (configs/chunking.yaml):
  chunk_size_chars: 1000
  overlap_chars: 150
  min_chunk_chars: 50
  respect_code_fences: true
  respect_yaml_blocks: true

Validation Results (src/corpus/validate_chunks.py):
  Total chunk files:                39 / 39 (100%)
  Total chunks produced:            1008
  Unique chunk IDs:                 1008 (100% unique)
  Orphan chunks:                    0
  Empty chunks:                     0
  Code fence split violations:      0

Chunk distribution:
  Character length: mean=879.3, min=100, max=5784
  Estimated tokens (~4 char/tok):
    Total corpus tokens:  221,585
    Per-chunk: mean=219.8, min=25, max=1446

Determinism: CONFIRMED — byte-identical output on two consecutive --force runs.
```

### 3.2 Budget Check: Corpus Tokens vs Compute Plan

The pre-registered evidence-token budget (§6) specifies per-query retrieval of top-k chunks.
With k = 5 chunks × 220 tokens/chunk × 110 queries × 6 arms = **726,000 tokens of evidence**
per generator model per full evaluation run. At 4,201–4,226 tok/s prefill on Kaggle T4 x2,
this takes ~2.9 minutes of prefill — well within the 2.60 elapsed hours budgeted for generators.

### 3.3 Pilot Set Verification

| Check | Result |
|---|---|
| All 10 items have `item_id` prefix `dev-` | ✓ PASS |
| All 10 items present in `data/benchmark/pilot_set.json` | ✓ PASS |
| No near-duplicates (4-gram Jaccard ≥ 0.30) among 10 items | ✓ PASS |
| Items restricted to dev set (no `test-` prefix items exist yet) | ✓ PASS |
| Stratification vs preregistered "proportional mix" | ⚠ See DEV-003 |

### 3.4 Stratification Discrepancy (DEV-003)

The user request specified `4 factual, 2 procedural, 2 diagnostic, 1 multi_hop, 1 unanswerable`.
The actual pilot has `2 factual, 2 procedural, 2 diagnostic, 2 multi_hop, 2 unanswerable`.
The preregistration mandates only "proportional mix" for pilot items — no exact count is specified.
Discrepancy logged in `docs/deviations.md` as DEV-003. **Human decision required** (see §6).

---

## 4. Open Problems and UNVERIFIED Items

1. **UNVERIFIED**: T_pilot (elapsed minutes for the 10-item calibration). Cannot calculate adapted N_tier1 until measured.
2. **UNVERIFIED**: OSF pre-registration deposit not yet completed (human action required; see §5).
3. **UNVERIFIED**: Test-set hash — no test items have been generated or frozen yet.
4. **UNVERIFIED**: Inter-annotator agreement (volunteer not yet scheduled).
5. **UNVERIFIED**: Programmatic spot-check results — programmatic generation not started.
6. `UNVERIFIED`: Upstream Git commit SHAs for K8s/Docker documentation pages (retained from G2).

---

## 5. Registration, Attestation, Freeze & Evaluation Sequence

(Drawn from `docs/preregistration.md` §8 and `docs/registration_record.md`)

| Step | Who | Status | Blocking Gate |
|---|---|---|---|
| **1.** Pre-registration protocol committed at v2.6 (`d8633a0`, tag `prereg-v2.6`) | Agent | ✅ DONE | — |
| **2.** OSF pre-registration deposit (PDF/MD export of `docs/preregistration.md`) | **Human only** | ❌ NOT DONE | G10 (before evaluation) |
| **3.** Human attestation inserted in `docs/registration_record.md` §3 | **Human only** | ❌ NOT DONE | G10 |
| **4.** OSF DOI / URL and registration timestamp recorded in `docs/registration_record.md` | **Human only** | ❌ NOT DONE | G10 |
| **5.** Pilot annotation timing (T_pilot logged) + N_tier1 adaptation | **Human** + Agent | ❌ NOT DONE | G3 seal |
| **6.** Inter-annotator agreement (kappa ≥ 0.70) on 35-item volunteer subset | Human + Volunteer | ❌ NOT DONE | G3 seal |
| **7.** Full benchmark annotation (Tier 1 natural + Tier 2 programmatic spot-check) | Human + Agent | ❌ NOT DONE | G3 seal |
| **8.** Test-set compiled, SHA-256 frozen, recorded in `docs/registration_record.md` | Agent | ❌ NOT DONE | G10 |
| **9.** Evaluation runs on test set | Agent (Kaggle) | ❌ NOT DONE | G10 |

> [!CAUTION]
> Steps 2–4 are **human-only**. The agent cannot deposit to OSF, cannot sign the attestation,
> and cannot insert the DOI. These are explicitly listed as "Human-only work" in `AGENTS.md`.
> Do NOT mark these steps as complete unless you, the human researcher, have done them.

---

## 6. Threats to Validity

- **Pilot stratification (DEV-003)**: The 2-2-2-2-2 pilot split may slightly over-represent
  multi_hop and unanswerable relative to schema proportions. Impact is low (pilot calibrates
  speed only), but requires human decision to close.
- **Code fence integrity in chunks**: The revised chunker verified 0 split violations.
  However, some very long `<pre>` blocks (max 5,784 chars) may contain code that spans
  chunks when they appear as a single atom. These are preserved intact; human reviewers should
  validate that such chunks are not truncated during retrieval.
- **Live URL snapshot drift**: Corpus was downloaded 2026-11-21. Any documentation updates
  to kubernetes.io or docs.docker.com after that date are not captured. Integrity is anchored
  by SHA-256 hashes in MANIFEST_fetched.json.

---

## 7. Reviewer-Risk Rows Closed

- Partial close of **Row 74 ("Weak benchmark")**: Scaffolding, schema, annotation guide,
  kappa calculator, adjudication tools, and pilot set are all ready. Full close requires
  completed annotation with kappa ≥ 0.70.

---

## 8. Questions for the Human Researcher (STOP GATE)

1. **Pilot stratification**: Accept current 2-2-2-2-2 split (closing DEV-003) or re-balance?
2. **Timing the pilot**: Please use the annotation worksheet in `data/benchmark/G3_pilot_annotation_worksheet.md`
   and record your start time, per-item times, and end time.
3. **OSF registration**: When will you deposit the pre-registration on OSF? (Required before G10.)

Do not freeze the test set, run model evaluation, or modify `docs/preregistration.md`.
