#!/usr/bin/env python3
"""
config_cli_generator.py — Programmatic generator for Tier 2 benchmark items.

Generates 55 answerable benchmark items (gold by construction from CLI flags,
configuration parameters, and API specifications across Kubernetes and Docker):
  - 17 Factual
  - 16 Procedural
  - 13 Diagnostic
  - 9 Multi-Hop

Conforms to data/benchmark/schema.json and inherits from GeneratorBase.
"""

import sys
from pathlib import Path
from typing import Any, Dict, List

_PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from data.benchmark.programmatic_generators.generator_base import (
    GeneratorBase,
    VALID_CATEGORIES,
)


class ConfigCliGenerator(GeneratorBase):
    generator_name: str = "ConfigCliGenerator"

    # Pre-defined deterministic gold specifications from frozen corpus
    RAW_ITEMS = [
        # --- FACTUAL (17 items) ---
        {
            "category": "factual",
            "seq": 1,
            "difficulty": 1,
            "question_text": "In Kubernetes, what is the maximum allowed size limit for a ConfigMap object?",
            "required_claims": ["A ConfigMap is limited to 1 MiB in size."],
            "source_passage_ids": ["k8s-config-001_c0004"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 2,
            "difficulty": 1,
            "question_text": "In a Kubernetes ConfigMap, what data formats are accepted by the binaryData field?",
            "required_claims": ["The binaryData field can contain binary data as base64-encoded strings."],
            "source_passage_ids": ["k8s-config-001_c0003"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 3,
            "difficulty": 1,
            "question_text": "What is the default type assigned to a Kubernetes Secret when no type is specified in its manifest?",
            "required_claims": ["When no secret type is explicitly configured, Kubernetes defaults to the Opaque secret type."],
            "source_passage_ids": ["k8s-config-002_c0001"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 4,
            "difficulty": 1,
            "question_text": "In a Kubernetes Deployment RollingUpdateStrategy, what is the default percentage value for maxSurge?",
            "required_claims": ["Kubernetes by default sets the maxSurge value to 25%."],
            "source_passage_ids": ["k8s-rollback-001_c0024"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 5,
            "difficulty": 1,
            "question_text": "In a Kubernetes Deployment RollingUpdateStrategy, what is the default percentage value for maxUnavailable?",
            "required_claims": ["Kubernetes by default sets the maxUnavailable value to 25%."],
            "source_passage_ids": ["k8s-rollback-001_c0024"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 6,
            "difficulty": 1,
            "question_text": "In a Kubernetes Deployment spec, what is the default value of revisionHistoryLimit if not explicitly specified?",
            "required_claims": ["The default value for revisionHistoryLimit in a Deployment is 10."],
            "source_passage_ids": ["k8s-deploy-001_c0022"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 7,
            "difficulty": 1,
            "question_text": "What type of IP address does Kubernetes assign to a Service object by default?",
            "required_claims": ["Kubernetes assigns the Service a cluster IP address used by the virtual IP mechanism."],
            "source_passage_ids": ["k8s-svc-001_c0006"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 8,
            "difficulty": 2,
            "question_text": "What is the default port range allocated for Kubernetes NodePort services?",
            "required_claims": ["Kubernetes allocates NodePort services from a default range of 30000 to 32767."],
            "source_passage_ids": ["k8s-svc-001_c0012"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 9,
            "difficulty": 1,
            "question_text": "In Docker, does data stored inside a tmpfs mount persist after the container stops?",
            "required_claims": ["tmpfs mounts do not persist data beyond the current container session."],
            "source_passage_ids": ["docker-storage-001_c0004"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "factual",
            "seq": 10,
            "difficulty": 1,
            "question_text": "Where is the data of a Docker volume physically stored on the system?",
            "required_claims": ["Volume data is stored on the filesystem of the host machine."],
            "source_passage_ids": ["docker-storage-001_c0002"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "factual",
            "seq": 11,
            "difficulty": 1,
            "question_text": "What is the default network driver assigned to standalone containers in Docker when no network is specified?",
            "required_claims": ["Docker connects standalone containers to the default bridge network."],
            "source_passage_ids": ["docker-network-001_c0002"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "factual",
            "seq": 12,
            "difficulty": 1,
            "question_text": "In Docker, how does using the host network driver affect container network port isolation?",
            "required_claims": ["With host networking, the container shares the host network namespace and does not get its own isolated IP address."],
            "source_passage_ids": ["docker-network-001_c0003"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "factual",
            "seq": 13,
            "difficulty": 1,
            "question_text": "In a Dockerfile HEALTHCHECK command, what exit status indicates a healthy container?",
            "required_claims": ["An exit status of 0 indicates that the container is healthy and ready for use."],
            "source_passage_ids": ["docker-health-001_c0118"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "factual",
            "seq": 14,
            "difficulty": 1,
            "question_text": "In a Dockerfile HEALTHCHECK instruction, what is the default value for the --interval option?",
            "required_claims": ["The default interval for HEALTHCHECK is 30 seconds."],
            "source_passage_ids": ["docker-health-001_c0119"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "factual",
            "seq": 15,
            "difficulty": 1,
            "question_text": "What is the default scaling evaluation tolerance for a Kubernetes HorizontalPodAutoscaler?",
            "required_claims": ["The default tolerance for HorizontalPodAutoscaler scaling actions is 0.1."],
            "source_passage_ids": ["k8s-hpa-001_c0007"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 16,
            "difficulty": 2,
            "question_text": "What scope of permissions is granted by the default cluster-admin ClusterRole in Kubernetes?",
            "required_claims": ["cluster-admin allows super-user access to perform any action on any resource across all namespaces or within a namespace."],
            "source_passage_ids": ["k8s-rbac-001_c0030"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "factual",
            "seq": 17,
            "difficulty": 1,
            "question_text": "In Kubernetes, what is the designated purpose of the kube-system namespace?",
            "required_claims": ["The kube-system namespace is reserved for objects created by the Kubernetes system."],
            "source_passage_ids": ["k8s-ns-001_c0002"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },

        # --- PROCEDURAL (16 items) ---
        {
            "category": "procedural",
            "seq": 1,
            "difficulty": 1,
            "question_text": "What Docker Compose command starts application containers in detached background mode?",
            "required_claims": ["Use 'docker compose up -d' to start services in the background."],
            "source_passage_ids": ["docker-compose-001_c0007"],
            "applicable_versions": ["Compose v2+"]
        },
        {
            "category": "procedural",
            "seq": 2,
            "difficulty": 1,
            "question_text": "What Docker Compose command stops services and removes named volumes declared in the Compose file?",
            "required_claims": ["Use 'docker compose down -v' to stop services and remove attached volumes."],
            "source_passage_ids": ["docker-compose-001_c0007"],
            "applicable_versions": ["Compose v2+"]
        },
        {
            "category": "procedural",
            "seq": 3,
            "difficulty": 2,
            "question_text": "What Docker CLI command deploys a stack to a Swarm using a specified compose file?",
            "required_claims": ["Use 'docker stack deploy --compose-file <file> <stack-name>' to deploy a stack on Swarm."],
            "source_passage_ids": ["docker-deploy-002_c0001"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "procedural",
            "seq": 4,
            "difficulty": 1,
            "question_text": "What kubectl command rolls back a Deployment to a specific historical revision, such as revision 2?",
            "required_claims": ["Use 'kubectl rollout undo deployment/<name> --to-revision=2' to rollback to revision 2."],
            "source_passage_ids": ["k8s-rollback-001_c0028"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 5,
            "difficulty": 1,
            "question_text": "What kubectl command checks the ongoing progress of a Deployment rollout?",
            "required_claims": ["Use 'kubectl rollout status deployment/<name>' to monitor rollout progress."],
            "source_passage_ids": ["k8s-rollback-001_c0005"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 6,
            "difficulty": 1,
            "question_text": "What kubectl command displays the detailed rollout history of revision 2 of a Deployment?",
            "required_claims": ["Use 'kubectl rollout history deployment/<name> --revision=2' to inspect revision details."],
            "source_passage_ids": ["k8s-rollback-001_c0027"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 7,
            "difficulty": 2,
            "question_text": "How do you pause a Deployment rollout in Kubernetes before applying multiple updates?",
            "required_claims": ["Use 'kubectl rollout pause deployment/<name>' to pause an active rollout."],
            "source_passage_ids": ["k8s-deploy-001_c0020"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 8,
            "difficulty": 2,
            "question_text": "What command dumps the complete diagnostic state of a Kubernetes cluster to stdout?",
            "required_claims": ["Use 'kubectl cluster-info dump' to output the complete cluster diagnostic state."],
            "source_passage_ids": ["k8s-incident-001_c0001"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 9,
            "difficulty": 2,
            "question_text": "What kubectl command binds the admin ClusterRole to user bob within namespace acme?",
            "required_claims": ["Use 'kubectl create rolebinding bob-admin-binding --clusterrole=admin --user=bob --namespace=acme'."],
            "source_passage_ids": ["k8s-rbac-001_c0044"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 10,
            "difficulty": 2,
            "question_text": "What kubectl command binds the cluster-admin ClusterRole to user root across the entire cluster?",
            "required_claims": ["Use 'kubectl create clusterrolebinding root-cluster-admin-binding --clusterrole=cluster-admin --user=root'."],
            "source_passage_ids": ["k8s-rbac-001_c0044"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 11,
            "difficulty": 1,
            "question_text": "What Docker CLI command streams real-time events from the Docker daemon?",
            "required_claims": ["Use 'docker system events' or 'docker events' to stream real-time events from the server."],
            "source_passage_ids": ["docker-incident-002_c0001"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "procedural",
            "seq": 12,
            "difficulty": 1,
            "question_text": "What OS-independent command checks whether the Docker daemon is currently running?",
            "required_claims": ["Run 'docker info' to verify whether the Docker daemon is running."],
            "source_passage_ids": ["docker-incident-003_c0001"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "procedural",
            "seq": 13,
            "difficulty": 2,
            "question_text": "How is a Kubernetes Secret mounted as a read-only volume in a Pod container specification?",
            "required_claims": ["Define a volume under spec.volumes with secret.secretName, and reference it in container volumeMounts with readOnly: true."],
            "source_passage_ids": ["k8s-config-002_c0003"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 14,
            "difficulty": 2,
            "question_text": "How do you mark a ConfigMap as immutable in its YAML manifest?",
            "required_claims": ["Set the field 'immutable: true' at the top level of the ConfigMap specification."],
            "source_passage_ids": ["k8s-config-001_c0015"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 15,
            "difficulty": 2,
            "question_text": "What flag must be passed to kubectl delete deployment to prevent running pods from being terminated when deleting a Deployment?",
            "required_claims": ["Use the '--cascade=orphan' flag with kubectl delete deployment to keep pods running."],
            "source_passage_ids": ["k8s-rollback-001_c0019"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "procedural",
            "seq": 16,
            "difficulty": 1,
            "question_text": "What kubectl command retrieves detailed status, condition, and event history for a down node?",
            "required_claims": ["Run 'kubectl describe node <node-name>' to inspect detailed node status and events."],
            "source_passage_ids": ["k8s-incident-001_c0001"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },

        # --- DIAGNOSTIC (13 items) ---
        {
            "category": "diagnostic",
            "seq": 1,
            "difficulty": 2,
            "question_text": "When diagnosing a Pod in CrashLoopBackOff, what does container status Succeeded signify regarding restarts?",
            "required_claims": ["Succeeded indicates all containers terminated successfully and will not be restarted."],
            "source_passage_ids": ["k8s-pod-002_c0006"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 2,
            "difficulty": 2,
            "question_text": "When a Deployment rollout shows ImagePullBackOff, what automatic action does the Deployment controller take?",
            "required_claims": ["The Deployment controller stops the rollout automatically and stops scaling up the new ReplicaSet."],
            "source_passage_ids": ["k8s-rollback-001_c0024"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 3,
            "difficulty": 2,
            "question_text": "What resource conditions commonly cause a newly created Kubernetes Pod to remain stuck in Pending?",
            "required_claims": ["A Pod remains stuck in Pending when cluster CPU or Memory supply is exhausted, preventing scheduling."],
            "source_passage_ids": ["k8s-incident-004_c0001"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 4,
            "difficulty": 2,
            "question_text": "What node status indicates an unreachable node in Kubernetes, and after what timeout are its pods evicted?",
            "required_claims": ["An unreachable node reports NotReady status, and pods are evicted after five minutes of NotReady status."],
            "source_passage_ids": ["k8s-incident-001_c0001"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 5,
            "difficulty": 1,
            "question_text": "In kubectl describe pod output, what are the three possible states reported for a container?",
            "required_claims": ["Container state is one of Waiting, Running, or Terminated."],
            "source_passage_ids": ["k8s-incident-003_c0004"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 6,
            "difficulty": 2,
            "question_text": "What does the binary Ready condition signify regarding service traffic routing to a Pod?",
            "required_claims": ["Ready indicates the pod can service requests and should be added to matching service load balancing pools."],
            "source_passage_ids": ["k8s-incident-003_c0005"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 7,
            "difficulty": 1,
            "question_text": "When Docker returns 'Cannot connect to the Docker daemon', what two root causes are indicated?",
            "required_claims": ["The Docker daemon is not running locally, or the remote daemon host is unreachable."],
            "source_passage_ids": ["docker-incident-003_c0001"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "diagnostic",
            "seq": 8,
            "difficulty": 1,
            "question_text": "What health indicator in docker ps output shows that a container's HEALTHCHECK probe is passing?",
            "required_claims": ["The container status column in docker ps displays '(healthy)' when health checks succeed."],
            "source_passage_ids": ["docker-health-001_c0120"],
            "applicable_versions": ["API 1.25+"]
        },
        {
            "category": "diagnostic",
            "seq": 9,
            "difficulty": 2,
            "question_text": "What happens if a Deployment manifest is updated with a narrower selector that does not match old Pod labels?",
            "required_claims": ["The old ReplicaSet is orphaned and a brand-new ReplicaSet is created."],
            "source_passage_ids": ["k8s-rollback-001_c0020"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 10,
            "difficulty": 2,
            "question_text": "How can an administrator verify that a Deployment created a new ReplicaSet and scaled down the old one?",
            "required_claims": ["Run 'kubectl get rs' to verify the new ReplicaSet desired count equals target replicas and the old ReplicaSet shows 0."],
            "source_passage_ids": ["k8s-rollback-001_c0012"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 11,
            "difficulty": 1,
            "question_text": "In Deployment status, what is the operational difference between UP-TO-DATE and AVAILABLE replica counts?",
            "required_claims": ["UP-TO-DATE indicates replicas updated to the desired template, while AVAILABLE indicates replicas ready to serve users."],
            "source_passage_ids": ["k8s-rollback-001_c0005"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 12,
            "difficulty": 2,
            "question_text": "How do you retrieve previous container logs for a container that has crashed and restarted?",
            "required_claims": ["Use 'kubectl logs <pod-name> --previous' to retrieve logs from the terminated container instance."],
            "source_passage_ids": ["k8s-incident-003_c0004"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "diagnostic",
            "seq": 13,
            "difficulty": 2,
            "question_text": "What error occurs if a user executes docker stack deploy on a Swarm worker node instead of a manager node?",
            "required_claims": ["The command fails because docker stack deploy is a cluster management command that must run on a manager node."],
            "source_passage_ids": ["docker-deploy-002_c0001"],
            "applicable_versions": ["API 1.25+"]
        },

        # --- MULTI-HOP (9 items) ---
        {
            "category": "multi_hop",
            "seq": 1,
            "difficulty": 3,
            "question_text": "How does Kubernetes connect a Service object to individual pod endpoint addresses using EndpointSlices?",
            "required_claims": ["The Service controller scans for matching pods and updates EndpointSlices linked by the kubernetes.io/service-name label."],
            "source_passage_ids": ["k8s-svc-001_c0006", "k8s-svc-001_c0010"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 2,
            "difficulty": 3,
            "question_text": "What sequence of ReplicaSet scaling operations occurs when updating a Deployment while an earlier rollout is still progressing?",
            "required_claims": ["The Deployment creates a new ReplicaSet, scales it up, adds the active ReplicaSet to old ReplicaSets, and scales it down."],
            "source_passage_ids": ["k8s-rollback-001_c0018", "k8s-rollback-001_c0012"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 3,
            "difficulty": 3,
            "question_text": "In Kubernetes RBAC, how does a RoleBinding link user subjects to cluster-wide permissions defined in a ClusterRole within a single namespace?",
            "required_claims": ["A RoleBinding references a ClusterRole in roleRef to grant that ClusterRole's permissions solely within the binding's namespace."],
            "source_passage_ids": ["k8s-rbac-001_c0001", "k8s-rbac-001_c0006"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 4,
            "difficulty": 2,
            "question_text": "How does defining a ConfigMap and mounting it into a Pod spec expose key-value data to container applications?",
            "required_claims": ["The ConfigMap is referenced in spec.volumes and mounted at a container path where data entries appear as individual files."],
            "source_passage_ids": ["k8s-config-001_c0001", "k8s-config-001_c0003"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 5,
            "difficulty": 2,
            "question_text": "How does mounting a Secret as a volume ensure base64-encoded credentials are presented as readable files to container processes?",
            "required_claims": ["The Secret volume automatically decodes base64 data keys into plaintext files at the specified container mountPath."],
            "source_passage_ids": ["k8s-config-002_c0002", "k8s-config-002_c0003"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 6,
            "difficulty": 2,
            "question_text": "In Docker Compose, how do service declarations and network configurations combine to allow container-to-container communication?",
            "required_claims": ["Services declared in the same Compose file attach to a shared default network and resolve each other by service name."],
            "source_passage_ids": ["docker-compose-001_c0001", "docker-compose-001_c0007"],
            "applicable_versions": ["Compose v2+"]
        },
        {
            "category": "multi_hop",
            "seq": 7,
            "difficulty": 3,
            "question_text": "Why must an administrator use --cascade=orphan when recreating a Deployment whose label selector must be modified?",
            "required_claims": ["Because label selectors are immutable, recreating the Deployment without --cascade=orphan terminates existing Pods, causing downtime."],
            "source_passage_ids": ["k8s-rollback-001_c0019", "k8s-rollback-001_c0020"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 8,
            "difficulty": 3,
            "question_text": "What cascade of events occurs across node and controller-manager components when a Kubernetes node loses network connectivity?",
            "required_claims": ["The node transitions to NotReady, events are logged, and after five minutes the controller-manager evicts pods from the down node."],
            "source_passage_ids": ["k8s-incident-001_c0001", "k8s-incident-001_c0002"],
            "applicable_versions": [">=1.26", "<=1.31"]
        },
        {
            "category": "multi_hop",
            "seq": 9,
            "difficulty": 3,
            "question_text": "How does the HorizontalPodAutoscaler use Pod resource metrics to calculate replica ratios and determine scaling actions?",
            "required_claims": ["HPA averages metrics across all Pods, divides by target utilization, and triggers scaling if the ratio exceeds tolerance 0.1."],
            "source_passage_ids": ["k8s-hpa-001_c0005", "k8s-hpa-001_c0007"],
            "applicable_versions": [">=1.26", "<=1.31"]
        }
    ]

    def generate_batch(self, n: int = 55) -> List[Dict[str, Any]]:
        """Generate exactly n programmatic answerable items."""
        items = []
        for raw in self.RAW_ITEMS[:n]:
            cat = raw["category"]
            seq = raw["seq"]
            item_id = self._make_item_id("test", cat, seq)
            item = {
                "item_id": item_id,
                "tier": 2,
                "category": cat,
                "question_text": raw["question_text"],
                "question_type": "answerable",
                "difficulty": raw["difficulty"],
                "required_claims": raw["required_claims"],
                "source_passage_ids": raw["source_passage_ids"],
                "applicable_versions": raw["applicable_versions"],
                "valid_from": "2026-11-21",
                "valid_to": None,
                "annotator_id": "PROGRAMMATIC",
                "adjudicator_id": None,
                "adjudication_notes": f"Generated by {self.generator_name} from frozen corpus documentation.",
                "kappa_flag": False,
                "change_event_ids": [],
                "construction": "programmatic",
                "programmatic_generator": self.generator_name,
            }
            items.append(item)
        return items

    def validate_item(self, item: Dict[str, Any]) -> List[str]:
        """Validate domain and generator specific constraints."""
        errors = []
        iid = item.get("item_id", "<unknown>")
        if item.get("tier") != 2:
            errors.append(f"[{iid}] Tier must be 2")
        if item.get("construction") != "programmatic":
            errors.append(f"[{iid}] construction must be 'programmatic'")
        if not item.get("source_passage_ids"):
            errors.append(f"[{iid}] source_passage_ids must be non-empty")
        return errors


if __name__ == "__main__":
    gen = ConfigCliGenerator()
    batch = gen.generate_batch(55)
    print(f"Generated {len(batch)} items.")
    report = gen.run_spot_check(batch, spot_check_fraction=0.10)
    print(f"Spot check (10%): {report['decision']}, Sample size: {report['sample_size']}, Errors: {report['errors_found']}")
    if report["decision"] != "PASS":
        print("ERRORS:", report["error_details"])
        sys.exit(1)
