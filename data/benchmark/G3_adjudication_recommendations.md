# Gate G3 — Adjudication Recommendations (Evidence-Based, Not Applied)

**Date**: 2026-11-23  
**Status**: RECOMMENDATIONS ONLY — original worksheets are UNCHANGED  
**Authority**: These corrections were derived from full corpus chunk evidence (see `G3_evidence_audit.md`).  
**Action required**: Human approval of each correction before applying to the Tier 1 validation worksheet.

---

## Purpose

During the evidence audit of 9 inter-rater disagreements, 5 primary-rater verdicts were found
to be artefacts of the truncated worksheet excerpt, not genuine evidence failures. The full
corpus chunk on disk clearly supports the candidate claim in each case.

These are recorded here as **adjudication recommendations** without modifying the original
worksheet (`data/benchmark/G3_tier1_validation_worksheet.md`), consistent with the
primary author's instruction on 2026-11-23.

---

## Recommended Corrections to Tier 1 Validation Worksheet

### REC-01 — `test-fac-020`
| Field | Value |
|---|---|
| **Question** | What does an image mount in Docker do, and what are its read/write characteristics? |
| **Claim** | An image mount makes the contents of another image available inside a container as a read-only mount. |
| **Current R1 verdict** | Amend (Preserved in original worksheet) |
| **R1 annotation note** | "The visible excerpt explains image mounts but does not establish their read-only behavior." |
| **Full chunk** | `docker-storage-001_c0004` |
| **Full chunk evidence** | "The mounted image is **read-only** and isn't part of the container's own image…" |
| **Assessment** | The full chunk explicitly states "read-only." R1's Amend was caused by the truncated worksheet excerpt cutting before this sentence. |
| **Recommended correction** | Accept |
| **Status** | **APPROVED BY PRIMARY AUTHOR (2026-11-23) — Decision A** |

---

### REC-02 — `test-fac-023`
| Field | Value |
|---|---|
| **Question** | When targetPort is omitted in a Kubernetes Service port definition, what value does it default to? |
| **Claim** | By default, the targetPort is set to the same value as the port field. |
| **Current R1 verdict** | Amend (Preserved in original worksheet) |
| **R1 annotation note** | "The targetPort default is consistent with Kubernetes behavior, but the displayed passage does not show that rule." |
| **Full chunk** | `k8s-svc-001_c0006` |
| **Full chunk evidence** | Note callout: "By default and for convenience, the **targetPort is set to the same value as the port field**." |
| **Assessment** | The full chunk contains this sentence verbatim in a Note callout that the truncated excerpt did not reach. |
| **Recommended correction** | Accept |
| **Status** | **APPROVED BY PRIMARY AUTHOR (2026-11-23) — Decision A** |

---

### REC-03 — `test-fac-025`
| Field | Value |
|---|---|
| **Question** | In Kubernetes RBAC, what is the default permission model of rules contained within a Role? |
| **Claim** | RBAC permissions are purely additive with no deny rules. |
| **Current R1 verdict** | Amend (Preserved in original worksheet) |
| **R1 annotation note** | "Kubernetes RBAC permissions are additive, with no deny rules, but the excerpt does not show this explicitly." |
| **Full chunk** | `k8s-rbac-001_c0001` |
| **Full chunk evidence** | "Permissions are **purely additive** (there are no \"deny\" rules)." |
| **Assessment** | The full chunk contains this verbatim in the second paragraph; the worksheet excerpt showed only the first paragraph (API object types). |
| **Recommended correction** | Accept |
| **Status** | **APPROVED BY PRIMARY AUTHOR (2026-11-23) — Decision A** |

---

### REC-04 — `test-pro-020`
| Field | Value |
|---|---|
| **Question** | How do you set a descriptive change cause annotation on a Deployment using kubectl annotate? |
| **Claim** | Use `kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"`. |
| **Current R1 verdict** | Amend (Preserved in original worksheet) |
| **R1 annotation note** | "The annotation command is valid, but the relevant source text is truncated." |
| **Full chunk** | `k8s-rollback-001_c0026` |
| **Full chunk evidence** | "Annotating the Deployment with `kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"`" |
| **Assessment** | The full chunk shows the exact command. The worksheet excerpt showed only the rollout history table (CHANGE-CAUSE=\<none\>), not the annotation command paragraph below it. |
| **Recommended correction** | Accept |
| **Status** | **APPROVED BY PRIMARY AUTHOR (2026-11-23) — Decision A** |

---

### REC-05 — `test-dia-017`
| Field | Value |
|---|---|
| **Question** | Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled? |
| **Claim** | The scheduler logs explanation messages in the events section of kubectl describe pod output. |
| **Current R1 verdict** | Accept |
| **R1 annotation note** | (none — R1 accepted; R2 volunteer Amended) |
| **Full chunk** | `k8s-incident-004_c0001` |
| **Full chunk evidence** | "Look at the output of the kubectl describe … command above. There should be **messages from the scheduler** about why it can not schedule your pod." |
| **Assessment** | The chunk establishes scheduler messages appear in `kubectl describe` output, but does NOT name "events section." The claim adds "in the events section" — a correct but unattested specificity. Additionally, "logs" is imprecise: scheduler messages appear as Pod Events, not in `kubectl logs`. |
| **Recommended correction** | Amend — revise claim to: "Look at the output of `kubectl describe pod`; there should be messages from the scheduler explaining why the pod cannot be scheduled." |
| **Status** | PENDING — not applied |

---

## Items Confirmed Correct (No Correction Needed)

| Item | R1 Verdict | Assessment |
|---|---|---|
| `test-fac-019` | Accept | Full chunk is verbatim — Accept is correct |
| `test-pro-022` | Amend | Genuine issue: correct command shown only as a typo form |
| `test-pro-027` | Amend | Genuine issue: "roles" not attested in chunk |
| `test-dia-018` | Amend | Genuine gap: `--previous` not in cited chunk |

---

## How to Apply These Corrections

When the primary author is ready to apply any recommendation:

1. Open `data/benchmark/G3_tier1_validation_worksheet.md`
2. For each approved REC, update the `[X]` checkbox and revise the annotation note
3. Notify the agent — it will re-run the kappa analysis against the independent volunteer verdicts once available

**None of these corrections are pre-authorised. Each requires explicit approval.**

---

*Source: `G3_evidence_audit.md` — Full Evidence Audit & Remediation Plan, 2026-11-23*
