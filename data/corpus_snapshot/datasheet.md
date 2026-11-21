# Corpus Datasheet

**Version:** 1.0  
**Date:** PLACEHOLDER_FETCH_DATE  
**Study:** OKF vs RAG for DevOps Assistants — Zero-Budget Empirical Study  
**Domain:** Domain 1 — Kubernetes + Docker + Deployment/Rollback + Incident Response

---

> **Datasheets for Datasets** format adapted from Gebru et al. (2021),
> *Datasheets for Datasets*, Communications of the ACM 64(12):86-92.

---

## 1. Motivation

**For what purpose was the dataset created?**  
This corpus snapshot was created to serve as the fixed knowledge source for evaluating two retrieval-augmented question-answering architectures — Operational Knowledge Frames (OKF) and standard RAG — against a hand-validated benchmark of DevOps questions. The corpus is intentionally narrow-domain: Kubernetes workload management, Docker deployment and service management, deployment/rollback procedures, and incident response/debugging for containerised systems.

**Who created the dataset, and on behalf of which entity?**  
Created by the primary researcher for a zero-budget empirical study targeting an IEEE/ACM venue. No commercial funding. No data was purchased.

**Who funded the creation of the dataset?**  
Unfunded. All source documents are free and publicly accessible official documentation published under open licenses (Creative Commons Attribution 4.0 for Kubernetes docs; Docker docs under Apache 2.0 / CC).

---

## 2. Composition

**What do the instances represent?**  
Each instance is a documentation page (HTML) fetched from the official Kubernetes (`kubernetes.io/docs`) or Docker (`docs.docker.com`) documentation websites. After fetching, pages are stripped to plain text and segmented into overlapping character-level chunks (1000 chars, 150-char overlap).

**How many instances are there in total?**

| Item | Planned | Actual |
|------|---------|--------|
| Source documents | 39 | PLACEHOLDER_ACTUAL_DOCS |
| Total chunks | — | PLACEHOLDER_TOTAL_CHUNKS |
| Total characters (plain text) | — | PLACEHOLDER_TOTAL_CHARS |

**What data does each instance contain?**

Each raw document: `{id, title, url, category, version_range, raw_html_path, sha256, fetch_timestamp, size_bytes}`

Each chunk: `{chunk_id, source_id, text, char_start, char_end, source_title, source_url, version_range, snapshot_date}`

**Is there a label or target associated with each instance?**  
No. The corpus is an unlabelled document collection. Labels (gold answers, required claims) are part of the benchmark, not the corpus.

**Is any information missing from individual instances?**  
Some pages may contain JavaScript-rendered content that is not captured by a plain HTTP GET. Navigation bars, sidebars, and boilerplate are stripped during HTML-to-text conversion but cannot be guaranteed fully removed. Version-specific content is included as-is from the fetched page (see version_range field).

**Are relationships between instances explicit?**  
Implicit only: source_id links chunks back to their parent document. No cross-document links are recorded.

**Are there recommended data splits?**  
Not applicable. The corpus is used as a retrieval index (not split for training/testing). The benchmark items are separately split.

**Are there any errors, sources of noise, or redundancies?**  
- Some Kubernetes documentation pages link to identical content under multiple anchors (e.g., `deployment/#rolling-back-a-deployment` duplicates content from the main Deployment page). This is handled at chunking time by identical-text deduplication. PLACEHOLDER_DEDUP_COUNT duplicate chunks removed.
- Navigation boilerplate may persist as short, low-information chunks. The minimum chunk character threshold (50 chars) discards most of these.
- Pages change over time. The snapshot is pinned by fetch timestamp and SHA-256.

**Is the dataset self-contained or does it link to external resources?**  
Self-contained: raw HTML files are stored locally in `data/corpus_snapshot/raw/`. URLs are recorded for reference and reproducibility verification.

**Does the dataset contain data that might be considered confidential or sensitive?**  
No. All content is from publicly accessible official documentation.

---

## 3. Collection Process

**How was the data collected?**  
Via automated HTTP GET requests to official documentation websites using the Python `requests` library. No authentication, no scraping of paywalled or private content. Each URL was fetched once, with polite rate-limiting (≥1.5 s between requests). User-Agent identifies this as academic research.

**Who was involved in data collection?**  
Automated script (`src/corpus/fetch_corpus.py`) executed by the primary researcher.

**Over what time-frame was the data collected?**  
PLACEHOLDER_FETCH_DATE_RANGE (single snapshot; not a longitudinal collection).

**Were any ethical review processes conducted?**  
Not applicable for publicly accessible documentation pages with permissive licenses.

**Does the dataset relate to people?**  
No. The corpus contains only technical documentation, not personal data.

**Was the data collected directly from the subject or via third parties?**  
Directly from the official documentation websites of the Kubernetes project (CNCF) and Docker Inc.

---

## 4. Preprocessing / Cleaning / Labeling

**Was any preprocessing done?**  
Yes:
1. **HTML stripping**: HTML is converted to plain text using `html.parser` (stdlib). Navigation, header, footer, script, and style tags are discarded. Block-level tags produce newlines.
2. **Whitespace normalisation**: runs of whitespace collapsed; triple+ newlines reduced to double newline.
3. **Chunking**: plain-text documents are segmented into 1000-character windows with 150-character overlap (sliding window, character-level). Chunks shorter than 50 characters are discarded.

**Was the raw data saved in addition to the preprocessed/cleaned data?**  
Yes. Raw HTML files are preserved in `data/corpus_snapshot/raw/` and are not modified.

**Is the software used to preprocess available?**  
Yes. See `src/corpus/fetch_corpus.py` and `src/corpus/chunk_corpus.py` in the project repository.

**Is the preprocessing deterministic?**  
Yes. Given the same raw HTML, the chunking output is deterministic. The raw HTML is pinned by SHA-256 hash in `MANIFEST_fetched.json`.

---

## 5. Uses

**Has the dataset been used for any tasks already?**  
No. Created specifically for this study.

**What tasks could the dataset be used for?**  
- Retrieval-augmented QA for DevOps domains (Kubernetes, Docker)
- Evaluation of knowledge-frame-based retrieval methods
- Automated documentation QA benchmarking

**Is there anything about the composition or collection that would impact future uses?**  
- The snapshot is pinned to a specific date. Documentation evolves; conclusions drawn from this corpus may not hold for later documentation versions.
- The corpus is narrow-domain (39 pages). It is not suitable for general-domain QA evaluation.
- Kubernetes docs are licensed under CC BY 4.0; Docker docs under Apache 2.0. Attribution is required for any redistribution.

**Are there tasks for which the dataset should not be used?**  
- Training language models without reviewing the upstream licenses.
- As a live documentation source (the snapshot may become stale).
- Any use that requires complete or authoritative Kubernetes/Docker coverage.

---

## 6. Distribution

**Will the dataset be distributed?**  
The corpus will be released as part of the study's replication package, subject to license compliance. Raw HTML is redistributed under the terms of the upstream licenses (CC BY 4.0 for Kubernetes docs; Apache 2.0 for Docker docs).

**When will the dataset be distributed?**  
Alongside the study's camera-ready submission or preprint release.

**Will the dataset be distributed under a copyright or other IP license?**  
The raw HTML content retains the upstream license. The chunk annotations and manifest metadata are released under CC BY 4.0.

**Have any third parties imposed IP-based restrictions on the data?**  
Not to the researcher's knowledge. All URLs are publicly accessible. UNVERIFIED: exact redistribution terms for Docker documentation — human researcher must verify before final submission.

---

## 7. Maintenance

**Who maintains the dataset?**  
The primary researcher, for the duration of the study.

**Will the dataset be updated?**  
No. The corpus snapshot is intentionally frozen at fetch time for reproducibility. The snapshot timestamp and SHA-256 hashes serve as the integrity record.

**If the dataset becomes obsolete, how will this be communicated?**  
The datasheet and MANIFEST_fetched.json include explicit snapshot timestamps. Users should verify currency against the current official documentation before reuse.

**Is there a repository in which others can contribute?**  
The replication package will be archived (Zenodo or OSF) after submission.

**What are the contact details for dataset-related questions?**  
PLACEHOLDER_AUTHOR_EMAIL

---

## Appendix A: Document Inventory

| ID | Title | URL | Category | Versions |
|----|-------|-----|----------|----------|
| k8s-deploy-001 | Kubernetes Deployments | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ | kubernetes_deployment | 1.26-1.31 |
| k8s-deploy-002 | Rolling Update Strategy | https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/ | kubernetes_deployment | 1.26-1.31 |
| k8s-deploy-003 | ReplicaSet | https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/ | kubernetes_deployment | 1.26-1.31 |
| k8s-deploy-004 | StatefulSets | https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/ | kubernetes_deployment | 1.26-1.31 |
| k8s-deploy-005 | DaemonSet | https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/ | kubernetes_deployment | 1.26-1.31 |
| k8s-rollback-001 | Deployment Rollback | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-back-a-deployment | kubernetes_rollback | 1.26-1.31 |
| k8s-rollback-002 | kubectl rollout | https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/ | kubernetes_rollback | 1.26-1.31 |
| k8s-rollback-003 | kubectl rollout undo | https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_undo/ | kubernetes_rollback | 1.26-1.31 |
| k8s-rollback-004 | kubectl rollout history | https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_history/ | kubernetes_rollback | 1.26-1.31 |
| k8s-svc-001 | Services | https://kubernetes.io/docs/concepts/services-networking/service/ | kubernetes_networking | 1.26-1.31 |
| k8s-svc-002 | Ingress | https://kubernetes.io/docs/concepts/services-networking/ingress/ | kubernetes_networking | 1.26-1.31 |
| k8s-pod-001 | Pods | https://kubernetes.io/docs/concepts/workloads/pods/ | kubernetes_core | 1.26-1.31 |
| k8s-pod-002 | Pod Lifecycle | https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ | kubernetes_core | 1.26-1.31 |
| k8s-pod-003 | Liveness/Readiness/Startup Probes | https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/ | kubernetes_core | 1.26-1.31 |
| k8s-storage-001 | Persistent Volumes | https://kubernetes.io/docs/concepts/storage/persistent-volumes/ | kubernetes_storage | 1.26-1.31 |
| k8s-config-001 | ConfigMaps | https://kubernetes.io/docs/concepts/configuration/configmap/ | kubernetes_config | 1.26-1.31 |
| k8s-config-002 | Secrets | https://kubernetes.io/docs/concepts/configuration/secret/ | kubernetes_config | 1.26-1.31 |
| k8s-hpa-001 | Horizontal Pod Autoscaling | https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/ | kubernetes_scaling | 1.26-1.31 |
| k8s-incident-001 | Troubleshooting Clusters | https://kubernetes.io/docs/tasks/debug/debug-cluster/ | incident_response | 1.26-1.31 |
| k8s-incident-002 | Troubleshooting Applications | https://kubernetes.io/docs/tasks/debug/debug-application/ | incident_response | 1.26-1.31 |
| k8s-incident-003 | Debug Running Pods | https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/ | incident_response | 1.26-1.31 |
| k8s-incident-004 | Debug Pods and ReplicationControllers | https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/ | incident_response | 1.26-1.31 |
| k8s-incident-005 | Debug Services | https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/ | incident_response | 1.26-1.31 |
| k8s-kubectl-001 | kubectl Cheat Sheet | https://kubernetes.io/docs/reference/kubectl/quick-reference/ | kubernetes_reference | 1.26-1.31 |
| k8s-kubectl-002 | kubectl Overview | https://kubernetes.io/docs/reference/kubectl/ | kubernetes_reference | 1.26-1.31 |
| docker-deploy-001 | Docker Compose Deploy Services | https://docs.docker.com/compose/how-tos/deploy/ | docker_deployment | 24.x-27.x |
| docker-deploy-002 | Docker Stack Deploy | https://docs.docker.com/reference/cli/docker/stack/deploy/ | docker_deployment | 24.x-27.x |
| docker-deploy-003 | Docker Service Update | https://docs.docker.com/reference/cli/docker/service/update/ | docker_deployment | 24.x-27.x |
| docker-deploy-004 | Docker Service Rollback | https://docs.docker.com/reference/cli/docker/service/rollback/ | docker_rollback | 24.x-27.x |
| docker-compose-001 | Docker Compose Overview | https://docs.docker.com/compose/intro/compose-application-model/ | docker_compose | v2.x |
| docker-compose-002 | Docker Compose File Reference | https://docs.docker.com/reference/compose-file/ | docker_compose | v2.x |
| docker-incident-001 | Docker Container Logs | https://docs.docker.com/reference/cli/docker/container/logs/ | incident_response | 24.x-27.x |
| docker-incident-002 | Docker System Events | https://docs.docker.com/reference/cli/docker/system/events/ | incident_response | 24.x-27.x |
| docker-incident-003 | Docker Troubleshooting Guide | https://docs.docker.com/engine/daemon/troubleshoot/ | incident_response | 24.x-27.x |
| docker-storage-001 | Docker Storage Overview | https://docs.docker.com/engine/storage/ | docker_storage | 24.x-27.x |
| docker-network-001 | Docker Networking Overview | https://docs.docker.com/engine/network/ | docker_networking | 24.x-27.x |
| docker-health-001 | Docker HEALTHCHECK | https://docs.docker.com/reference/dockerfile/#healthcheck | docker_deployment | 24.x-27.x |
| k8s-ns-001 | Namespaces | https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/ | kubernetes_core | 1.26-1.31 |
| k8s-rbac-001 | RBAC Authorization | https://kubernetes.io/docs/reference/access-authn-authz/rbac/ | kubernetes_security | 1.26-1.31 |

---

## Appendix B: PLACEHOLDER and UNVERIFIED Items

| Item | Status | Notes |
|------|--------|-------|
| PLACEHOLDER_FETCH_DATE | PLACEHOLDER | Replace with actual fetch date after `fetch_corpus.py` run |
| PLACEHOLDER_ACTUAL_DOCS | PLACEHOLDER | Replace with actual fetched doc count |
| PLACEHOLDER_TOTAL_CHUNKS | PLACEHOLDER | Replace with actual chunk count from `corpus_stats.py` |
| PLACEHOLDER_TOTAL_CHARS | PLACEHOLDER | Replace with actual character count |
| PLACEHOLDER_DEDUP_COUNT | PLACEHOLDER | Replace with actual deduplication count |
| PLACEHOLDER_FETCH_DATE_RANGE | PLACEHOLDER | Replace with actual fetch date range |
| PLACEHOLDER_AUTHOR_EMAIL | PLACEHOLDER | Replace with researcher contact |
| Docker docs redistribution license | UNVERIFIED | Human must verify exact redistribution terms before submission |
| All 39 URLs resolve and return current content | UNVERIFIED | Verified only by running `fetch_corpus.py` |
