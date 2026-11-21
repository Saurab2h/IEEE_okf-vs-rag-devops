# Annotation Guide — Gold Benchmark Items
## OKF vs RAG for DevOps Assistants — G3 Benchmark Scaffolding
**Version:** 1.0 | **Gate:** G3 | **Study pre-registration:** `docs/preregistration.md` v2.6

---

> [!IMPORTANT]
> This guide governs annotation of **gold benchmark items only**. Never consult, run, or share any experimental system output during annotation. The volunteer annotator must be strictly blind to all LLM candidate drafts, model names, and arm identities (§5.3 of pre-registration).

---

## A. Atomic Claim Definition and Decomposition

### What Is an Atomic Claim?

An **atomic claim** is the smallest verifiable proposition that a correct answer must assert. Each claim must:

1. Express exactly **one fact** that can be independently checked against official documentation.
2. Be **falsifiable** — it has a clear true/false evaluation when compared to a given answer passage.
3. Be **self-contained** — it makes sense and can be evaluated without reading the other claims on the list.
4. Use **precise terminology** matching the official documentation (avoid paraphrasing that changes meaning).

### Decomposition Examples

**Question:** "What is the default grace period for pod termination in Kubernetes?"

| ❌ Bad (non-atomic) | ✅ Good (atomic) |
|---|---|
| "Kubernetes waits 30 seconds before killing, sends SIGTERM first and then SIGKILL." | "The default `terminationGracePeriodSeconds` value is 30." |
| | "The kubelet sends SIGTERM to the container's main process at the start of the grace period." |
| | "After the grace period expires, the kubelet sends SIGKILL to any still-running processes." |

**Rules for splitting:**
- If a claim contains "and" or "then" joining two facts → split into two claims.
- If a claim includes a condition and a consequence → split into the condition claim + the consequence claim.
- If a claim references a command and its effect → keep together only if the command is part of the fact (e.g., the command *is* the procedure).

### Claim Count Guidelines
| Difficulty | Expected claim count |
|---|---|
| 1 (Easy) | 2–4 claims |
| 2 (Medium) | 3–6 claims |
| 3 (Hard) | 5–8 claims |

Do not add claims beyond what official documentation directly supports. **Never infer or extrapolate.**

---

## B. Source Citation Format

Every claim must be grounded in a specific corpus passage. After annotation, each item's `source_passage_ids` field must list the `chunk_id` values (from `data/corpus_snapshot/chunks/`) of all passages that directly support one or more required claims.

**Citation format in annotation worksheets:**

```
[SOURCE: chunk_id=k8s-pod-lifecycle-042, title="Pod Lifecycle — Kubernetes", url="https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/"]
```

**Rules:**
- Cite only passages you have personally read in the corpus snapshot.
- If a claim is supported by two passages (e.g., concept + command reference), list both chunk IDs.
- If you cannot find a supporting passage in the corpus, **do not write the claim**. Write `NO_SOURCE` and flag the item for removal.
- For unanswerable items: `source_passage_ids` is intentionally empty. No citation needed.

---

## C. Unanswerable Item Criteria

An item is **unanswerable** (and should have `question_type=unanswerable`, `required_claims=[]`) when any of the following perturbation conditions apply:

| Perturbation Type | Description | Example |
|---|---|---|
| **Deleted key concept** | A core concept in the question has been removed from the documentation scope | "How does Kubernetes handle pod scheduling in Docker Swarm mode?" (Swarm ≠ Kubernetes) |
| **Negated key condition** | A condition in the question is the opposite of what the documentation supports | "What flag prevents `kubectl apply` from updating existing resources?" (no such flag exists as described) |
| **Fictitious version specifier** | The question asks about a version that does not exist in official docs | "What is the default `terminationGracePeriodSeconds` in Kubernetes v0.9?" |
| **Nonsensical entity substitution** | A real component is replaced with a fabricated term | "How do you configure the Docker `HYPERVOLUME` instruction?" |

**Annotator decision rule:** Ask yourself: *"Can a correct, well-grounded answer be constructed entirely from the provided corpus?"*  
- **Yes** → `question_type=answerable`  
- **No, because the question presupposes something false or non-existent** → `question_type=unanswerable`

**Do not mark an item unanswerable simply because you don't know the answer.** Only mark it unanswerable if the question is *structurally* unanswerable given the corpus.

---

## D. Difficulty Rating Scale

| Rating | Label | Criteria |
|---|---|---|
| **1** | Easy | The answer is explicitly stated in a single corpus passage. Single-hop. No inference required. Standard terminology. |
| **2** | Medium | The answer requires combining information from 2–3 passages **or** requires moderate inference (e.g., identifying the cause of a symptom, applying a procedure to a scenario). |
| **3** | Hard | The answer requires 3+ passage hops, version-specific details that differ across versions, precise procedural sequencing where order matters, or understanding the interaction of multiple system components. |

**Calibration tip:** When in doubt between 1 and 2, ask: "Would a junior DevOps engineer who has read the docs once need to synthesize information, or just look it up?" Synthesis = 2.

---

## E. Inter-Rater Disagreement Resolution Protocol

### Step 1 — Flag Disagreements
After the volunteer annotator completes the 35-item double-annotation subset, run:
```bash
python data/benchmark/kappa_calculator.py annotator_A.json annotator_B.json
```
This prints Cohen's κ, Gwet's AC₁, percent agreement (Pₒ), and the pre-registered decision.

### Step 2 — Apply the Decision Table (pre-registered §5.3)

| Condition | Interpretation | Action |
|---|---|---|
| (κ ≥ 0.70 OR AC₁ ≥ 0.75) AND Pₒ ≥ 85% | High Agreement | Accept immediately; adjudicate minor disagreements only |
| (0.60 ≤ κ < 0.70 OR 0.65 ≤ AC₁ < 0.75) with Pₒ ≥ 80% **OR** (κ ≥ 0.70 OR AC₁ ≥ 0.75) with 80% ≤ Pₒ < 85% | Moderate Agreement | Targeted clarification; adjudicate all discordant items; proceed with freeze |
| (κ < 0.60 AND AC₁ < 0.65) OR Pₒ < 80% | Inadequate Agreement | **STOP GATE** — do not freeze; revise guidelines; re-annotate |

### Step 3 — Adjudication
For each disagreement, generate the adjudication spreadsheet:
```bash
python data/benchmark/adjudication_sheet_generator.py annotator_A.json annotator_B.json
```
The adjudicator (primary author) resolves each row in the CSV and runs the import script to merge decisions into the gold file. All adjudication decisions are logged in `adjudication_notes` and in `data/benchmark/adjudication.json`.

### Step 4 — Log and Report
- Log the final κ, AC₁, Pₒ values and 95% bootstrap CIs in `docs/gates/G3_benchmark.md`.
- If agreement is Moderate or below, disclose in the manuscript's *Threats to Validity* section.

---

## F. 10-Item Pilot Instructions (Stratified Calibration Pilot)

> [!NOTE]
> The 10-item pilot is drawn from the **dev set** (not the test set), as pre-registered in §5.1 and §5.2. Use `data/benchmark/pilot_set.json` as the annotation target.

### Before You Start
1. Read Sections A–E of this guide completely.
2. Have the corpus snapshot index open (`data/corpus_snapshot/MANIFEST.json`).
3. Have a timer (phone stopwatch is fine).
4. Work independently. Do not discuss items with the other annotator until after both have submitted.

### For Each Item
1. **Start the timer** when you begin reading the question.
2. Read the question text carefully.
3. Locate the supporting passage(s) in the corpus snapshot.
4. Write the atomic claims one per line. Each claim should use `DRAFT: ` as a prefix during the pilot phase.
5. Fill in `source_passage_ids`, `applicable_versions`, and `difficulty`.
6. **Stop the timer** when you finalize your claims for this item.
7. Record your elapsed time in minutes (to one decimal place) in the annotation worksheet.

### Timing Target
- Target: **5.0 minutes per item** (pre-registered pilot unit time, §5.1).
- If you are consistently taking > 7 minutes per item, flag this immediately — the adaptation rule (§5.2) will be triggered.

### Pilot Completion
After all 10 items:
1. Sum your elapsed times and divide by 10 to compute μ_unit (minutes/item).
2. Report μ_unit to the primary author.
3. Submit your completed `pilot_set.json` with updated claims and source IDs.

The primary author will compute the adapted benchmark size using:
```
N_tier1_adapted = max(30, floor((291.6 - 0.10 × N_tier2 × μ_unit) / μ_unit))
```

---

## Quick Reference Checklist

Before submitting any annotated item, verify:
- [ ] All required fields are present (see `data/benchmark/schema.json`)
- [ ] Every required claim is atomic (one fact, falsifiable, self-contained)
- [ ] Every claim has a corresponding `chunk_id` in `source_passage_ids`
- [ ] `DRAFT: ` prefix is on each claim (pilot phase only; removed at freeze)
- [ ] `difficulty` is 1, 2, or 3 — not a range
- [ ] `annotator_id` is set to your identifier (not `PENDING`)
- [ ] Answerable items have ≥ 1 required claim
- [ ] Unanswerable items have `required_claims: []` and `source_passage_ids: []`
- [ ] Timer was started and stopped; elapsed time recorded in worksheet
