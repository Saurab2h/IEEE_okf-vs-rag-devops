# G0 Gate Report — Addendum (Revision 2)

**Date:** 2026-11-21
**Triggered by:** Human response to G0 questions

---

## Changes Made in This Revision

### Q1 — Both unverified papers are now confirmed

| Paper | ID | Confirmed title | Key characterization |
|---|---|---|---|
| TrainKB | arXiv:2608.21829 | "Training a Knowledge Base: Supervised Structure Learning for Agent-Curated Document Stores" (Pan & Yu, U. Nebraska–Lincoln) | Curator-agent loop trains doc store as non-parametric model; KBGym + PhantomWiki benchmarks; covers RQ1 (static QA) but not RQ2–5 |
| AppSci_AgenKC | doi:10.3390/app16136793 | "Agentic Knowledge Curation Versus Full-Context Retrieval: An Empirical Study of Retrieval Failure Topology in Long-Context LLM Systems" (Martín et al., Applied Sciences 16(13) 6793, 2026) | Compares agentic curation vs. full-context retrieval on Spanish legal documents; blind expert review; covers RQ1 analog but not RQ2–5 |

**Updated files:** `docs/related_work_matrix.csv`, `docs/novelty_risks.md`

**Novelty impact:** Both papers cover static QA quality only (partial RQ1). Neither studies update propagation, fidelity audit, maintenance cost, abstention, or the DevOps domain. Our unique contributions 1–6 from the G0 gate report all survive.

---

### Q2 — Pre-registration revised (v2.0)

Key changes to `docs/preregistration.md`:
- **SESOI raised from 5 pp to 10 pp** (matches honest MDE at n ≈ 110)
- **Honest MDE section added (§4.2):** At n = 110, Holm-adjusted alpha ≈ 0.005, discordance = 30% → MDE ≈ 10 pp (OR ≈ 3.0); stated as a Threats to Validity item
- **Pilot-triggered MDE update rule:** If dev-set discordance < 15%, MDE is recalculated and recorded in deviations (hypotheses are not changed)
- **Sample sizes updated (§4.1):** 100–120 test (fully human-validated), ~60 dev (lightly validated), ~120 change probes
- **Annotation plan updated (§5):** 1 primary annotator + 1 volunteer for 35-item kappa subset (stratified); kappa thresholds stated
- **Change-probe gold-answer plan added (§4.3):** Pre/post-change golds drafted by LLM, validated by primary annotator; stale classification rule defined; time budget estimated (~8h for probe golds within the total budget)

---

### Q3 — Venue

MSR 2027 remains a candidate, not a decision. Venue evaluation deferred to G12. At G12: agent retrieves current call, scope, page limit, and deadline from MSR's official pages and cites the source.

---

### Q4 — Annotation scale

Chosen: **Option A (modified).**
- 100–120 fully human-validated test items
- ~60 lightly validated dev items
- 1 volunteer for 35-item kappa subset
- Pre-registration updated accordingly

---

## Outstanding Actions Before Pre-Registration Can Be Committed

1. **Human reads `docs/preregistration.md` v2.0 and says "approved"**
2. **Agent commits the approved file and records the SHA in the document**

No further changes to the pre-registration are permitted after the commit unless a deviation is recorded in `docs/deviations.md`.
