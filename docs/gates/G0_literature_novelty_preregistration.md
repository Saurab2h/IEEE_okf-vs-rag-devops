# G0 Gate Report — Literature Protocol, Novelty Risks, Pre-Registration

**Gate:** G0 (STOP)
**Status:** AWAITING HUMAN APPROVAL
**Date:** 2026-11-21
**Phase:** A — Foundations

---

## 1. What Was Done

1. **Free-Resource Inventory** received and recorded in `docs/STATE.md`. Design implications derived (see §Design Constraints below).
2. **Repository scaffolded:** All directories from AGENTS.md spec created; `AGENTS.md`, `docs/PROJECT_PROMPT.md`, `docs/STATE.md`, `docs/gates/` initialized; initial git commit made (SHA: `822819a`).
3. **Literature searched:** 11 mandatory papers searched across arXiv, ACL Anthology, Zenodo, and web search. 9 of 11 confirmed to exist with matching titles/venues. 2 are UNVERIFIED.
4. **Search protocol written:** `docs/search_protocol.md` — databases, search strings, inclusion/exclusion criteria, re-run schedule.
5. **Related-work matrix built:** `docs/related_work_matrix.csv` — 12 entries (11 mandatory + 1 found in search), with what-measured / what-not / relation / positioning columns.
6. **Novelty risks assessed:** `docs/novelty_risks.md` — 6 unique contributions identified that survive the known literature; 2 risk rows remain open pending UNVERIFIED paper verification.
7. **Pre-registration drafted:** `docs/preregistration.md` — all RQs, two-sided hypotheses, TOST with SESOI = 5 pp, full statistical analysis plan, exclusion/stopping rules, descoping order, exploratory analysis list.

---

## 2. Evidence

| Artifact | Path | Status |
|---|---|---|
| Search protocol | `docs/search_protocol.md` | ✅ Written |
| Related-work matrix | `docs/related_work_matrix.csv` | ✅ 12 entries; 2 UNVERIFIED |
| Novelty risks | `docs/novelty_risks.md` | ✅ Written; 2 open risk rows |
| Pre-registration | `docs/preregistration.md` | ✅ DRAFT — needs git commit + SHA |
| AGENTS.md | `AGENTS.md` | ✅ Committed (SHA 822819a) |
| STATE.md | `docs/STATE.md` | ✅ Updated with inventory |

---

## 3. Open Problems and UNVERIFIED Items

| Item | Status | Action required |
|---|---|---|
| arXiv:2608.21829 "Training a Knowledge Base" | **UNVERIFIED** — search returned arXiv:2603.25737 instead | Human: check arxiv.org/abs/2608.21829 directly |
| doi:10.3390/app16136793 (Applied Sciences) | **UNVERIFIED** — not found in any search result | Human: check doi.org/10.3390/app16136793 directly |
| All 9 confirmed papers | Full text not yet read | Agent reads full text at G0-continuation; will update positioning notes |
| Pre-registration commit SHA | Not yet recorded | Commit `docs/preregistration.md` and record SHA in the file |
| Power analysis | Needs pilot discordance rates | Will be refined at G3 after pilot annotation |

---

## 4. Threats to Validity

| Threat | Severity | Mitigation |
|---|---|---|
| 2 mandatory papers unverified | High | Human verifies; agent updates matrix before proceeding |
| Full text of 9 papers not yet read | Medium | Agent reads before writing Related Work section (G13) |
| OKF v0.1 spec read from web summaries, not official document | Medium | Agent must read the official OKF spec (github.com/google-cloud-ai-gov/open-knowledge-format or equivalent) before building the OKF arm at G4 |
| 1 annotator, ≤10 hours | High (stated limitation) | Pre-registered as limitation; partial double-annotation target is 30% (unanswerable + multi-hop); local judge as discordance detector |
| 8 GB RAM constrains model size | Medium | Two smallest-family models (Llama 3.2 3B + Qwen2.5 3B); calibrated at G1.5 |

---

## 5. Reviewer-Risk Rows Closed

| Risk | Control | Evidence |
|---|---|---|
| Thin related work | Search protocol written; 9 verified, 2 pending | `docs/search_protocol.md`, `docs/related_work_matrix.csv` |
| No pre-registration | Pre-registration drafted with TOST, SESOI, stopping rules | `docs/preregistration.md` (pending commit) |
| Null results with no insight | TOST, failure taxonomy, decision framework pre-specified | `docs/preregistration.md` §1-3 |
| Novelty overlap not addressed | Difference table drafted in `docs/novelty_risks.md` | 6 unique contributions listed |

---

## 6. Questions for the Human (Action Required)

**Before proceeding to G1, the human must do the following:**

### Q1 — Verify 2 UNVERIFIED papers (required)
1. Go to `https://arxiv.org/abs/2608.21829` — does this paper exist? If yes, what is the title and do its contributions overlap with ours (compiled knowledge fidelity, maintenance cost)?
2. Go to `https://doi.org/10.3390/app16136793` — does this paper exist? If yes, what is the title and abstract?

**Report back:** Paste the title, authors, and 2-sentence abstract for each. If a paper does not exist, say "not found."

### Q2 — Approve the pre-registration (required before G1)
Review `docs/preregistration.md`. Specifically:
- Are the SESOI of **5 percentage points** reasonable for your DevOps use case?
- Are the five RQs correctly scoped?
- Any hypotheses you want added or removed?

If approved, say **"Pre-registration approved"** and I will commit it and record the SHA.

### Q3 — Venue suggestion (optional, helpful)
Based on the literature (this study best fits MSR, ICSE-NIER, or ASE given empirical SE + NLP intersection):
- **My recommendation:** **MSR 2027** (Mining Software Repositories) — DevOps + empirical SE + open data emphasis; 10-page limit; double-blind; well-matched.
- **Alternative:** **ICSE 2027 NIER track** (New Ideas and Emerging Results) for a 4-page position version if timeline is tight.
- Do you have a preference or deadline constraint?

### Q4 — Annotation commitment (required at G3, helpful now)
With ≤10 hours total annotation time:
- Target: ~380 items total (300 test + 80 dev) with 30% double-annotated = ~114 double-annotated items
- Realistic estimate: at ~5 min/item (judgment + source lookup) = **~32 hours** for a solo annotator on the full set
- This exceeds the ≤10h budget. Options:
  - **Option A:** Reduce test to ~100 items (fully within budget; reduces power, honest MDE increases to ~12 pp)
  - **Option B:** 100 dev + 100 test, with the full 10h on 100 test items at ~6 min/item
  - **Option C:** Use a local LLM to draft all answers; human spot-checks 30% (~90 items in ~9h); report as a limitation
  
  **My recommendation: Option C** — draft-and-verify with explicit limitation statement.

**Please choose before G3.**

---

## 7. Design Constraint Summary (from Free-Resource Inventory)

| Constraint | Implication | Action |
|---|---|---|
| 8 GB RAM, Apple Silicon, no GPU | Generators: Llama 3.2 3B Q4 (~2 GB) + Qwen2.5 3B Q4 (~2 GB) via Ollama; larger models on Kaggle | Calibrate at G1.5 |
| Kaggle (~30 GPU-h/week) + Colab (fallback) | Full eval on Kaggle; local for small jobs and smoke tests | Notebook runner at G10 |
| 1 annotator, ≤10h | Partial double-annotation (~30%); local judge as discordance detector; stated limitation | Decide scale at G3 (Q4 above) |
| Domain 1 only | Kubernetes + Docker + deployment/rollback + incident response | Confirmed |
| OKF compilation: Ollama (automated) | B arm is fully automated; no human compilation cost; human-minutes for review only | Log review time at G4 |
| Venue: TBD | Use IEEE two-column template as default; switch if venue is confirmed | Confirm at G12/G13 |
