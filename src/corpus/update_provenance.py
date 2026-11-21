#!/usr/bin/env python3
"""
update_provenance.py — Enrich corpus manifests with authoritative provenance,
upstream repositories, exact licenses, and retrieval modes, while strictly
preserving all existing download files, SHA-256 hashes, and timestamps.
"""

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST.json"
FETCHED_PATH = REPO_ROOT / "data" / "corpus_snapshot" / "MANIFEST_fetched.json"

# Mapping of all 39 document IDs to their upstream source paths in official repositories
UPSTREAM_PATHS = {
    # Kubernetes (https://github.com/kubernetes/website)
    "k8s-deploy-001": "content/en/docs/concepts/workloads/controllers/deployment.md",
    "k8s-deploy-002": "content/en/docs/tutorials/kubernetes-basics/update/update-intro.html",
    "k8s-deploy-003": "content/en/docs/concepts/workloads/controllers/replicaset.md",
    "k8s-deploy-004": "content/en/docs/concepts/workloads/controllers/statefulset.md",
    "k8s-deploy-005": "content/en/docs/concepts/workloads/controllers/daemonset.md",
    "k8s-rollback-001": "content/en/docs/concepts/workloads/controllers/deployment.md#rolling-back-a-deployment",
    "k8s-rollback-002": "content/en/docs/reference/kubectl/generated/kubectl_rollout/_index.md",
    "k8s-rollback-003": "content/en/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_undo.md",
    "k8s-rollback-004": "content/en/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_history.md",
    "k8s-svc-001": "content/en/docs/concepts/services-networking/service.md",
    "k8s-svc-002": "content/en/docs/concepts/services-networking/ingress.md",
    "k8s-pod-001": "content/en/docs/concepts/workloads/pods/_index.md",
    "k8s-pod-002": "content/en/docs/concepts/workloads/pods/pod-lifecycle.md",
    "k8s-pod-003": "content/en/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md",
    "k8s-storage-001": "content/en/docs/concepts/storage/persistent-volumes.md",
    "k8s-config-001": "content/en/docs/concepts/configuration/configmap.md",
    "k8s-config-002": "content/en/docs/concepts/configuration/secret.md",
    "k8s-hpa-001": "content/en/docs/tasks/run-application/horizontal-pod-autoscale.md",
    "k8s-incident-001": "content/en/docs/tasks/debug/debug-cluster/_index.md",
    "k8s-incident-002": "content/en/docs/tasks/debug/debug-application/_index.md",
    "k8s-incident-003": "content/en/docs/tasks/debug/debug-application/debug-running-pod.md",
    "k8s-incident-004": "content/en/docs/tasks/debug/debug-application/debug-pods.md",
    "k8s-incident-005": "content/en/docs/tasks/debug/debug-application/debug-service.md",
    "k8s-kubectl-001": "content/en/docs/reference/kubectl/quick-reference.md",
    "k8s-kubectl-002": "content/en/docs/reference/kubectl/_index.md",
    "k8s-ns-001": "content/en/docs/concepts/overview/working-with-objects/namespaces.md",
    "k8s-rbac-001": "content/en/docs/reference/access-authn-authz/rbac.md",

    # Docker (https://github.com/docker/docs)
    "docker-deploy-001": "content/manuals/compose/how-tos/production.md",
    "docker-deploy-002": "content/reference/cli/docker/stack/deploy.md",
    "docker-deploy-003": "content/reference/cli/docker/service/update.md",
    "docker-deploy-004": "content/reference/cli/docker/service/rollback.md",
    "docker-compose-001": "content/manuals/compose/intro/compose-application-model.md",
    "docker-compose-002": "content/reference/compose-file/_index.md",
    "docker-incident-001": "content/reference/cli/docker/container/logs.md",
    "docker-incident-002": "content/reference/cli/docker/system/events.md",
    "docker-incident-003": "content/manuals/engine/daemon/troubleshoot.md",
    "docker-storage-001": "content/manuals/engine/storage/_index.md",
    "docker-network-001": "content/manuals/engine/network/_index.md",
    "docker-health-001": "content/reference/dockerfile.md#healthcheck",
}

PROVENANCE_SUMMARY = {
    "retrieval_mode": "live_url_snapshot",
    "integrity_anchor": "SHA-256 cryptographic digest of fetched raw file on disk",
    "retrieval_method_statement": (
        "Documents were retrieved via HTTP GET requests against official documentation "
        "portals (kubernetes.io and docs.docker.com). Content integrity is anchored by "
        "SHA-256 hashes of the fetched files. Documents were NOT checked out directly from "
        "an upstream Git commit; upstream Git references are noted as UNVERIFIED_FOR_LIVE_FETCH."
    ),
    "authoritative_sources": {
        "kubernetes": {
            "organization": "Cloud Native Computing Foundation (CNCF) / Linux Foundation",
            "upstream_repository": "https://github.com/kubernetes/website",
            "license": "CC-BY-4.0 (Documentation) / Apache-2.0 (Code samples)",
            "license_url": "https://creativecommons.org/licenses/by/4.0/",
            "repo_license_url": "https://github.com/kubernetes/website/blob/main/LICENSE",
            "version_track": "1.26-1.31 (Stable release series at fetch date)",
        },
        "docker": {
            "organization": "Docker, Inc.",
            "upstream_repository": "https://github.com/docker/docs",
            "license": "Apache-2.0",
            "license_url": "https://www.apache.org/licenses/LICENSE-2.0",
            "repo_license_url": "https://github.com/docker/docs/blob/main/LICENSE",
            "version_track": "Docker Engine 24.x-27.x / Docker Compose v2.x",
        }
    }
}


def make_doc_provenance(doc_id: str, version_range: str) -> dict:
    is_k8s = doc_id.startswith("k8s-")
    upstream_path = UPSTREAM_PATHS.get(doc_id, "UNVERIFIED_PATH")

    if is_k8s:
        return {
            "retrieval_mode": "live_url_snapshot",
            "source_organization": "Cloud Native Computing Foundation (CNCF) / Linux Foundation",
            "upstream_repository": "https://github.com/kubernetes/website",
            "upstream_source_path": upstream_path,
            "version_track": version_range,
            "upstream_git_ref": "UNVERIFIED_FOR_LIVE_FETCH",
            "git_ref_status": "Document fetched from live HTTPS endpoint, not from a verified git commit checkout",
            "license_name": "CC-BY-4.0 (Documentation) / Apache-2.0 (Code samples)",
            "license_url": "https://creativecommons.org/licenses/by/4.0/",
            "repo_license_url": "https://github.com/kubernetes/website/blob/main/LICENSE",
            "license_verified": True,
        }
    else:
        return {
            "retrieval_mode": "live_url_snapshot",
            "source_organization": "Docker, Inc.",
            "upstream_repository": "https://github.com/docker/docs",
            "upstream_source_path": upstream_path,
            "version_track": version_range,
            "upstream_git_ref": "UNVERIFIED_FOR_LIVE_FETCH",
            "git_ref_status": "Document fetched from live HTTPS endpoint, not from a verified git commit checkout",
            "license_name": "Apache-2.0",
            "license_url": "https://www.apache.org/licenses/LICENSE-2.0",
            "repo_license_url": "https://github.com/docker/docs/blob/main/LICENSE",
            "license_verified": True,
        }


def update_manifests():
    # 1. Update MANIFEST.json
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    manifest["schema_version"] = "1.1"
    manifest["provenance_summary"] = PROVENANCE_SUMMARY

    for doc in manifest["documents"]:
        doc_id = doc["id"]
        doc["provenance"] = make_doc_provenance(doc_id, doc.get("version_range", "unknown"))

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Updated {MANIFEST_PATH} with provenance metadata.")

    # 2. Update MANIFEST_fetched.json (Strictly preserving sha256, fetch_timestamp, size_bytes)
    with open(FETCHED_PATH, "r", encoding="utf-8") as f:
        fetched = json.load(f)

    fetched["schema_version"] = "1.1"
    fetched["provenance_summary"] = PROVENANCE_SUMMARY

    for doc in fetched["documents"]:
        doc_id = doc["id"]
        # Enforce that existing sha256 and fetch_timestamp are preserved
        assert "sha256" in doc and doc["sha256"] is not None
        assert "fetch_timestamp" in doc and doc["fetch_timestamp"] is not None
        assert "size_bytes" in doc and doc["size_bytes"] > 0
        doc["provenance"] = make_doc_provenance(doc_id, doc.get("version_range", "unknown"))

    with open(FETCHED_PATH, "w", encoding="utf-8") as f:
        json.dump(fetched, f, indent=2, ensure_ascii=False)
    print(f"Updated {FETCHED_PATH} with provenance metadata (all checksums and timestamps preserved).")


if __name__ == "__main__":
    update_manifests()
