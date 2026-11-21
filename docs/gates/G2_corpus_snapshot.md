# Gate G2 Report — Corpus Snapshot & Manifest Sign-Off

- **Gate**: G2 (Corpus Snapshot & Manifest Sign-Off)
- **Status**: APPROVED BY HUMAN RESEARCHER (2026-11-22)
- **Date**: 2026-11-22
- **Target Venue**: IEEE/ACM MSR 2027 candidate

---

## 1. What Was Done

1. **Document Corpus Collection**:
   - Pinned and fetched **39 official documentation documents** covering Domain 1:
     - **Kubernetes (27 documents)**: Workloads (Deployment, Rolling Update, ReplicaSet, StatefulSet, DaemonSet), Rollback (`kubectl rollout`, `undo`, `history`), Services & Ingress, Pod Lifecycle & Probes, Storage (PV), ConfigMaps, Secrets, Horizontal Pod Autoscaling (HPA), Troubleshooting & Incident Response (Cluster, Application, Pods, Services), and CLI References.
     - **Docker (12 documents)**: Compose Deploy, Stack Deploy, Service Update, Service Rollback, Compose Application Model, Compose File Reference, Container Logs, System Events, Daemon Troubleshooting, Storage, Networking, and Dockerfile `HEALTHCHECK`.
   - Raw HTML volume: **16,936,254 bytes (~16.15 MB)** across 39 files on disk (`data/corpus_snapshot/raw/`).

2. **Authoritative Provenance & Licensing**:
   - Mapped every document to its official upstream Git repository:
     - Kubernetes: `https://github.com/kubernetes/website`
     - Docker: `https://github.com/docker/docs`
   - Verified content licenses with authoritative URLs:
     - Kubernetes docs: **CC-BY-4.0** (Documentation) / **Apache-2.0** (Code samples) ([creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/))
     - Docker docs: **Apache-2.0** ([apache.org/licenses/LICENSE-2.0](https://www.apache.org/licenses/LICENSE-2.0))
   - Mapped each document to its exact upstream Markdown source file path (e.g. `content/en/docs/concepts/workloads/controllers/deployment.md`).

3. **Honest Labeling & Revision Purity**:
   - In accordance with research integrity requirements, all 39 records are explicitly labeled:
     - `retrieval_mode: "live_url_snapshot"`
     - `upstream_git_ref: "UNVERIFIED_FOR_LIVE_FETCH"`
   - Avoids falsely claiming that rendered HTML pages were checked out from an upstream Git commit hash. Content integrity is anchored by the cryptographic SHA-256 digest of each fetched document.

4. **Archival & Restoration Verification**:
   - Tested full archive bundling and extraction:
     - Compressed archive: `data/corpus_snapshot/corpus_raw_snapshot.tar.gz` (`1,910,714 bytes (~1.91 MB)`)
     - Archive SHA-256 Checksum: `6b72df097521a0ac71e3dab08c43b2da392ec138991f521b7b99c42565fc4320`
     - Checksum file: `data/corpus_snapshot/corpus_raw_snapshot.tar.gz.sha256`
     - Restored files: 39 files
     - Checksum mismatches: **0 mismatches** (100% byte fidelity verified).
   - Documented exact commands in `data/corpus_snapshot/README.md`.

---

## 2. Evidence

- **Automated Validation (`python3 src/corpus/validate_manifest.py`)**:
  ```text
  ===========================================================================
  CORPUS MANIFEST & INTEGRITY VALIDATION
  Target Manifest: data/corpus_snapshot/MANIFEST_fetched.json
  ===========================================================================
  Total documents declared: 39

  --- VALIDATION SUMMARY ---
  Files present on disk:            39 / 39 (100%)
  Byte counts match:                39 / 39 (100%)
  Cryptographic SHA-256 match:      39 / 39 (100%)
  Provenance metadata populated:    39 / 39 (100%)
  Licenses verified:                39 / 39 (100%)
  Git refs flagged as UNVERIFIED:   39 / 39 (100%)

  --- PROVENANCE & LICENSE VERIFICATION ---
  1. Kubernetes Documentation (27 documents):
     - Organization: CNCF / Linux Foundation
     - Upstream Repo: https://github.com/kubernetes/website
     - License: CC-BY-4.0 (Documentation) / Apache-2.0 (Code samples)
     - License URL: https://creativecommons.org/licenses/by/4.0/
     - Retrieval Mode: live_url_snapshot (pinned by content hash, not git commit)
  2. Docker Documentation (12 documents):
     - Organization: Docker, Inc.
     - Upstream Repo: https://github.com/docker/docs
     - License: Apache-2.0
     - License URL: https://www.apache.org/licenses/LICENSE-2.0
     - Retrieval Mode: live_url_snapshot (pinned by content hash, not git commit)

  ✓ ALL 39 RECORDS VALIDATED SUCCESSFULLY. ZERO INTEGRITY ERRORS.
  ```
- **Provenance Commit**: `a30b138` (full: `a30b138cec4457b16d23eeb804e9c87d3fb0e1b4`).
- **Archive Reproducibility Test**: 0 mismatches across all 39 files upon round-trip extraction.

---

## 3. Open Problems and UNVERIFIED Items

1. `UNVERIFIED`: Upstream Git commit SHA for live HTML pages. Live rendered HTML pages from `kubernetes.io` and `docs.docker.com` contain site navigation, search scripts, and Hugo/static-site build headers. Their integrity is anchored by SHA-256 content hashes, not upstream Git commit SHAs.
2. `UNVERIFIED`: Real documentation diffs between K8s 1.26 $\rightarrow$ 1.31 and Docker 24.x $\rightarrow$ 27.x. The specific changelog diffs supplying the 16 real-diff change events will be enumerated and extracted at Gate G6 (Change Engine).
3. `UNVERIFIED`: OSF deposit and pre-registration attestation remain pending human deposit.

---

## 4. Threats to Validity

- **Live Web Page Rendering Artifacts**: The raw files are HTML pages downloaded from the live websites. While plain text extraction strips boilerplate headers, footers, and navigation scripts, subtle website styling or navigation breadcrumbs could theoretically appear in raw chunks. This will be inspected during chunk extraction in Gate G4.
- **Snapshot Pinnedness**: The corpus represents documentation as served on 2026-11-21. Future documentation updates on `kubernetes.io` or `docs.docker.com` will not affect this study, ensuring internal validity and reproducibility.

---

## 5. Reviewer-Risk Rows Closed

- **Reviewer-Risk Register Row 81 ("Reproducibility")**: Pinned snapshot inventory with cryptographic SHA-256 hashes, exact byte counts, license metadata, and verified archival/restoration protocol.
- **Reviewer-Risk Register Row 75 ("Confounded comparison")**: Establishes information parity—all experimental arms (A0, A, A+, B, C, B-plain) will derive their knowledge strictly from this verified 39-document snapshot.

---

## 6. Sign-Off & Approval Record

- **Human Decision**: APPROVED on 2026-11-22.
- **Approved Artifacts**:
  1. Corpus manifest: `data/corpus_snapshot/MANIFEST.json`
  2. Cryptographic inventory: `data/corpus_snapshot/MANIFEST_fetched.json` (39 documents, 16.15 MB, SHA-256 verified)
  3. Persistent archive: `data/corpus_snapshot/corpus_raw_snapshot.tar.gz` (`6b72df097521a0ac71e3dab08c43b2da392ec138991f521b7b99c42565fc4320`)
  4. Retained limitation labels: `retrieval_mode: "live_url_snapshot"`, `upstream_git_ref: "UNVERIFIED_FOR_LIVE_FETCH"`.
- **Next Phase**: Advance to Gate G3 (Benchmark Scaffolding & Pilot Set Annotation).
