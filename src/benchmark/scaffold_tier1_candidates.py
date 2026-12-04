#!/usr/bin/env python3
"""
scaffold_tier1_candidates.py — Scaffolds the 50 Tier 1 natural benchmark items:
  - 40 answerable natural items from untouched frozen corpus chunks
  - 10 perturbation unanswerable items
Combines with 65 Tier 2 items to form the 115-item candidate benchmark pool.
Sets kappa_flag=True on a stratified 35-item double-annotation subset.
"""

import copy
import json
import random
import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from data.benchmark.programmatic_generators.config_cli_generator import ConfigCliGenerator
from data.benchmark.programmatic_generators.perturbation_generator import PerturbationGenerator


TIER1_ANSWERABLE = [
    # --- FACTUAL (12 items: test-fct-018 to test-fct-029) ---
    {
        "category": "factual", "seq": 18, "difficulty": 1,
        "question_text": "In a Dockerfile, how do environment variables set using the ENV instruction behave when the container runs?",
        "required_claims": ["DRAFT: Environment variables set using the ENV instruction persist when a container is run."],
        "source_passage_ids": ["docker-health-001_c0051"], "applicable_versions": ["API 1.25+"]
    },
    {
        "category": "factual", "seq": 19, "difficulty": 1,
        "question_text": "In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image?",
        "required_claims": ["DRAFT: Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them."],
        "source_passage_ids": ["docker-health-001_c0046"], "applicable_versions": ["API 1.25+"]
    },
    {
        "category": "factual", "seq": 20, "difficulty": 1,
        "question_text": "What does an image mount in Docker do, and what are its read/write characteristics?",
        "required_claims": ["DRAFT: An image mount makes the contents of another image available inside a container as a read-only mount."],
        "source_passage_ids": ["docker-storage-001_c0004"], "applicable_versions": ["API 1.25+"]
    },
    {
        "category": "factual", "seq": 21, "difficulty": 1,
        "question_text": "Can a Kubernetes Deployment's label selector be updated after creation via kubectl patch or kubectl edit?",
        "required_claims": ["DRAFT: A Deployment's label selector is immutable after creation and cannot be updated via kubectl patch or kubectl edit."],
        "source_passage_ids": ["k8s-rollback-001_c0019"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 22, "difficulty": 1,
        "question_text": "In Kubernetes, what naming convention must a Service object name conform to?",
        "required_claims": ["DRAFT: The name of a Service object must be a valid RFC 1123 label name."],
        "source_passage_ids": ["k8s-svc-001_c0006"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 23, "difficulty": 1,
        "question_text": "When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?",
        "required_claims": ["DRAFT: By default, the targetPort is set to the same value as the port field."],
        "source_passage_ids": ["k8s-svc-001_c0006"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 24, "difficulty": 1,
        "question_text": "What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData?",
        "required_claims": ["DRAFT: Once marked immutable, it is not possible to revert the change or mutate data and binaryData fields."],
        "source_passage_ids": ["k8s-config-001_c0015"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 25, "difficulty": 1,
        "question_text": "In Kubernetes RBAC, what is the default permission model of rules contained within a Role?",
        "required_claims": ["DRAFT: RBAC permissions are purely additive with no deny rules."],
        "source_passage_ids": ["k8s-rbac-001_c0001"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 26, "difficulty": 1,
        "question_text": "What access permissions are granted to unauthenticated clients by the default kube-public namespace?",
        "required_claims": ["DRAFT: The kube-public namespace is readable by all clients including those not authenticated."],
        "source_passage_ids": ["k8s-ns-001_c0002"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 27, "difficulty": 1,
        "question_text": "Why should Kubernetes cluster users avoid creating custom namespaces with the prefix kube-?",
        "required_claims": ["DRAFT: The kube- prefix is reserved for Kubernetes system namespaces."],
        "source_passage_ids": ["k8s-ns-001_c0002"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 28, "difficulty": 1,
        "question_text": "What happens when a Deployment is updated while an existing rollout is currently in progress?",
        "required_claims": ["DRAFT: The Deployment creates a new ReplicaSet, starts scaling it up, and starts scaling down the previously progressing ReplicaSet."],
        "source_passage_ids": ["k8s-rollback-001_c0018"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "factual", "seq": 29, "difficulty": 1,
        "question_text": "Does the admin ClusterRole in Kubernetes allow write access to resource quotas or to the namespace itself?",
        "required_claims": ["DRAFT: The admin ClusterRole does not allow write access to resource quota or to the namespace itself."],
        "source_passage_ids": ["k8s-rbac-001_c0030"], "applicable_versions": [">=1.26", "<=1.31"]
    },

    # --- PROCEDURAL (12 items: test-prc-017 to test-prc-028) ---
    {
        "category": "procedural", "seq": 17, "difficulty": 1,
        "question_text": "What Docker Compose command views live log output of running containers for debugging?",
        "required_claims": ["DRAFT: Use 'docker compose logs' to view logs of running containers."],
        "source_passage_ids": ["docker-compose-001_c0007"], "applicable_versions": ["Compose v2+"]
    },
    {
        "category": "procedural", "seq": 18, "difficulty": 1,
        "question_text": "What Docker Compose command lists services along with their current container status?",
        "required_claims": ["DRAFT: Use 'docker compose ps' to list services and their current status."],
        "source_passage_ids": ["docker-compose-001_c0007"], "applicable_versions": ["Compose v2+"]
    },
    {
        "category": "procedural", "seq": 19, "difficulty": 1,
        "question_text": "What kubectl command rolls back a Deployment to its immediate previous revision?",
        "required_claims": ["DRAFT: Run 'kubectl rollout undo deployment/<name>' to rollback to the previous revision."],
        "source_passage_ids": ["k8s-rollback-001_c0028"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 20, "difficulty": 2,
        "question_text": "How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?",
        "required_claims": ["DRAFT: Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause=\"<message>\"'."],
        "source_passage_ids": ["k8s-rollback-001_c0026"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 21, "difficulty": 1,
        "question_text": "What command lists all existing namespaces in a Kubernetes cluster?",
        "required_claims": ["DRAFT: Run 'kubectl get namespace' to list all namespaces."],
        "source_passage_ids": ["k8s-ns-001_c0002"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 22, "difficulty": 2,
        "question_text": "What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?",
        "required_claims": ["DRAFT: Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1'."],
        "source_passage_ids": ["k8s-rollback-001_c0022"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 23, "difficulty": 1,
        "question_text": "What command inspects the ReplicaSets managed by Deployments in the current namespace?",
        "required_claims": ["DRAFT: Run 'kubectl get rs' to inspect ReplicaSet status and replica counts."],
        "source_passage_ids": ["k8s-rollback-001_c0012"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 24, "difficulty": 2,
        "question_text": "How do you grant the view ClusterRole to a service account named myapp in namespace acme?",
        "required_claims": ["DRAFT: Run 'kubectl create rolebinding myapp-view-binding --clusterrole=view --serviceaccount=acme:myapp --namespace=acme'."],
        "source_passage_ids": ["k8s-rbac-001_c0044"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 25, "difficulty": 2,
        "question_text": "How do you list hidden dotfile secret keys mounted inside a container volume using standard Linux commands?",
        "required_claims": ["DRAFT: Use 'ls -la' to display hidden files beginning with a dot character."],
        "source_passage_ids": ["k8s-config-002_c0003"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 26, "difficulty": 1,
        "question_text": "What kubectl command deletes both myapp and myapp-debug pods after a debugging session?",
        "required_claims": ["DRAFT: Run 'kubectl delete pod myapp myapp-debug'."],
        "source_passage_ids": ["k8s-incident-003_c0022"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 27, "difficulty": 1,
        "question_text": "What command inspects node health and status across the cluster?",
        "required_claims": ["DRAFT: Run 'kubectl get nodes' to see node readiness and roles."],
        "source_passage_ids": ["k8s-incident-001_c0001"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "procedural", "seq": 28, "difficulty": 1,
        "question_text": "What command starts all services defined in a compose.yaml file?",
        "required_claims": ["DRAFT: Run 'docker compose up' to start application services."],
        "source_passage_ids": ["docker-compose-001_c0007"], "applicable_versions": ["Compose v2+"]
    },

    # --- DIAGNOSTIC (9 items: test-dgn-014 to test-dgn-022) ---
    {
        "category": "diagnostic", "seq": 14, "difficulty": 2,
        "question_text": "What does a container's Ready field in describe pod output indicate regarding its readiness probe?",
        "required_claims": ["DRAFT: Ready indicates whether the container passed its last configured readiness probe."],
        "source_passage_ids": ["k8s-incident-003_c0004"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 15, "difficulty": 2,
        "question_text": "In a Pod's recent event log, what information do the Reason and Message fields provide?",
        "required_claims": ["DRAFT: Reason and Message tell you what specific event or issue occurred."],
        "source_passage_ids": ["k8s-incident-003_c0005"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 16, "difficulty": 2,
        "question_text": "Why do pods stop running on a Kubernetes worker node that transitions to NotReady status?",
        "required_claims": ["DRAFT: Pods are evicted after five minutes of NotReady status."],
        "source_passage_ids": ["k8s-incident-001_c0001"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 17, "difficulty": 2,
        "question_text": "Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled?",
        "required_claims": ["DRAFT: The scheduler logs explanation messages in the events section of kubectl describe pod output."],
        "source_passage_ids": ["k8s-incident-004_c0001"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 18, "difficulty": 2,
        "question_text": "When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?",
        "required_claims": ["DRAFT: Use 'kubectl logs <pod-name> -c <container> --previous' to retrieve previous instance logs."],
        "source_passage_ids": ["k8s-incident-003_c0004"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 19, "difficulty": 2,
        "question_text": "What does a Deployment's UP-TO-DATE count reflect during an in-progress rolling update?",
        "required_claims": ["DRAFT: UP-TO-DATE displays the number of replicas updated to achieve the desired Pod template state."],
        "source_passage_ids": ["k8s-rollback-001_c0005"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 20, "difficulty": 2,
        "question_text": "What happens to old ReplicaSets when a Deployment's label selector value is updated from v1 to v2?",
        "required_claims": ["DRAFT: Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created."],
        "source_passage_ids": ["k8s-rollback-001_c0020"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "diagnostic", "seq": 21, "difficulty": 1,
        "question_text": "How many total log events are returned by docker events before filters are applied?",
        "required_claims": ["DRAFT: Only the last 256 log events are returned."],
        "source_passage_ids": ["docker-incident-002_c0001"], "applicable_versions": ["API 1.25+"]
    },
    {
        "category": "diagnostic", "seq": 22, "difficulty": 2,
        "question_text": "What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?",
        "required_claims": ["DRAFT: Node events show the node has transitioned to NotReady status."],
        "source_passage_ids": ["k8s-incident-001_c0001"], "applicable_versions": [">=1.26", "<=1.31"]
    },

    # --- MULTI-HOP (7 items: test-mhp-010 to test-mhp-016) ---
    {
        "category": "multi_hop", "seq": 10, "difficulty": 2,
        "question_text": "How does an RBAC Role enforce namespace boundary restrictions, and how does a RoleBinding link subjects to it?",
        "required_claims": ["DRAFT: A Role always sets permissions within a specified namespace, and a RoleBinding binds subjects (such as User jane) to that Role."],
        "source_passage_ids": ["k8s-rbac-001_c0001", "k8s-rbac-001_c0006"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "multi_hop", "seq": 11, "difficulty": 3,
        "question_text": "How does a Kubernetes Service dynamically discover and update its EndpointSlices as backend Pods scale up?",
        "required_claims": ["DRAFT: The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices labeled with kubernetes.io/service-name."],
        "source_passage_ids": ["k8s-svc-001_c0006", "k8s-svc-001_c0010"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "multi_hop", "seq": 12, "difficulty": 3,
        "question_text": "Why does setting a ConfigMap to immutable reduce kube-apiserver load, and how does this affect application configuration updates?",
        "required_claims": ["DRAFT: Marking a ConfigMap immutable reduces load by closing watches, but requires deleting and recreating the ConfigMap and recreating pods to update configuration."],
        "source_passage_ids": ["k8s-config-001_c0015"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "multi_hop", "seq": 13, "difficulty": 3,
        "question_text": "When a Deployment rollout is updated with a bad container image, how do rollingUpdate parameters prevent a complete cluster outage?",
        "required_claims": ["DRAFT: The Deployment controller stops the rollout automatically based on maxUnavailable (default 25%) and stops scaling the new ReplicaSet."],
        "source_passage_ids": ["k8s-rollback-001_c0024"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "multi_hop", "seq": 14, "difficulty": 2,
        "question_text": "How does Docker Compose coordinate multiple services and volumes defined in a single file when services restart?",
        "required_claims": ["DRAFT: Compose starts declared services on a shared network and mounts defined volumes that persist across service stop and down cycles."],
        "source_passage_ids": ["docker-compose-001_c0001", "docker-compose-001_c0007"], "applicable_versions": ["Compose v2+"]
    },
    {
        "category": "multi_hop", "seq": 15, "difficulty": 3,
        "question_text": "How does the HorizontalPodAutoscaler compute currentMetricValue when targetAverageUtilization is specified across multiple Pods?",
        "required_claims": ["DRAFT: currentMetricValue is computed by taking the average of the metric across all Pods in the scale target, skipping scaling if within tolerance."],
        "source_passage_ids": ["k8s-hpa-001_c0007"], "applicable_versions": [">=1.26", "<=1.31"]
    },
    {
        "category": "multi_hop", "seq": 16, "difficulty": 3,
        "question_text": "Why must an administrator edit both the Deployment manifest and Pod template labels when narrowing a Deployment label selector?",
        "required_claims": ["DRAFT: Because the new Deployment will not see old Pods, editing both prevents API server validation errors while orphaning the old ReplicaSet."],
        "source_passage_ids": ["k8s-rollback-001_c0020"], "applicable_versions": [">=1.26", "<=1.31"]
    }
]


def generate_candidate_benchmark():
    # 1. Tier 2 items (65 items: 55 answerable + 10 perturbation)
    cli_gen = ConfigCliGenerator(seed=42)
    t2_answerable = cli_gen.generate_batch(55)

    perturb_gen = PerturbationGenerator(seed=42)
    t2_unans = perturb_gen.generate_batch(t2_answerable[:10], n=10)
    for idx, it in enumerate(t2_unans, 1):
        it["item_id"] = f"test-una-{idx:03d}"
        it["tier"] = 2
        it["valid_to"] = None

    tier2_items = t2_answerable + t2_unans

    # 2. Tier 1 items (50 items: 40 natural answerable + 10 perturbation)
    t1_items = []
    for raw in TIER1_ANSWERABLE:
        cat = raw["category"]
        seq = raw["seq"]
        item_id = f"test-{cat[:3] if cat != 'multi_hop' else 'mhp'}-{seq:03d}"
        item = {
            "item_id": item_id,
            "tier": 1,
            "category": cat,
            "question_text": raw["question_text"],
            "question_type": "answerable",
            "difficulty": raw["difficulty"],
            "required_claims": raw["required_claims"],
            "source_passage_ids": raw["source_passage_ids"],
            "applicable_versions": raw["applicable_versions"],
            "valid_from": "2026-11-21",
            "valid_to": None,
            "annotator_id": "PENDING",
            "adjudicator_id": None,
            "adjudication_notes": None,
            "kappa_flag": False,
            "change_event_ids": [],
            "construction": "natural",
            "programmatic_generator": None,
        }
        t1_items.append(item)

    # 10 Tier 1 perturbation unanswerable items
    t1_unans = perturb_gen.generate_batch(t1_items[:10], n=10)
    for idx, it in enumerate(t1_unans, 11):
        it["item_id"] = f"test-una-{idx:03d}"
        it["tier"] = 1
        it["construction"] = "perturbation"
        it["annotator_id"] = "PENDING"
        it["valid_to"] = None

    tier1_items = t1_items + t1_unans

    # Total 115 items
    full_benchmark = tier1_items + tier2_items

    # 3. Stratified sampling of 35 items for kappa_flag=True
    # 35 items: 25 from Tier 1, 10 from Tier 2 spot check
    rng = random.Random(42)
    t1_sample = rng.sample(tier1_items, 25)
    t2_sample = rng.sample(tier2_items, 10)
    kappa_set = set(it["item_id"] for it in t1_sample + t2_sample)

    for it in full_benchmark:
        it["kappa_flag"] = (it["item_id"] in kappa_set)

    return full_benchmark


if __name__ == "__main__":
    benchmark = generate_candidate_benchmark()
    out_path = Path("data/benchmark/candidate_benchmark_115.json")
    with open(out_path, "w") as f:
        json.dump(benchmark, f, indent=2)
    print(f"Generated {len(benchmark)} benchmark candidate items to {out_path}.")
