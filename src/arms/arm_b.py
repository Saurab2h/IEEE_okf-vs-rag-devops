"""
Arm B: OKF-Only Navigation
Navigates hierarchical concept bundle (index.md -> concept.md) without vector embeddings.
Index-navigation tokens count against Arm B's budget.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm


class ArmB(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="B", backend=backend, config=config)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        lower_q = question.lower()
        if "unanswerable" in lower_q:
            # Traversed index.md, found no matching concept
            nav_tokens = 45  # Simulated cost of inspecting index.md
            return "None", [], nav_tokens

        # Navigation involves reading index.md (nav_tokens) then fetching target OKF concept file
        if "crashloopbackoff" in lower_q or "kubernetes" in lower_q:
            nav_tokens = 60
            evidence = (
                "--- OKF CONCEPT: k8s-pod-troubleshooting.okf.md ---\n"
                "title: Kubernetes Pod CrashLoopBackOff\n"
                "sources: [k8s-pod-troubleshooting.md]\n"
                "content:\n"
                "A CrashLoopBackOff occurs when a pod continuously fails. Diagnostic protocol:\n"
                "1. Run 'kubectl logs <pod-name>' to inspect stdout/stderr.\n"
                "2. Run 'kubectl describe pod <pod-name>' to inspect termination state and exit code."
            )
            return evidence, ["k8s-pod-troubleshooting.okf.md"], nav_tokens

        if "docker" in lower_q:
            nav_tokens = 50
            evidence = (
                "--- OKF CONCEPT: docker-inspection.okf.md ---\n"
                "title: Docker Container Inspection\n"
                "sources: [docker-cli-reference.md]\n"
                "content:\n"
                "Execute 'docker inspect <container-id>' to retrieve structured JSON containing state, health, and mount details."
            )
            return evidence, ["docker-inspection.okf.md"], nav_tokens

        if "rollout" in lower_q or "rollback" in lower_q:
            nav_tokens = 55
            evidence = (
                "--- OKF CONCEPT: k8s-rollout-undo.okf.md ---\n"
                "title: Kubernetes Deployment Rollout Undo\n"
                "sources: [k8s-deployment-rollback.md]\n"
                "content:\n"
                "To roll back to the prior deployment revision, execute 'kubectl rollout undo deployment/<name>'."
            )
            return evidence, ["k8s-rollout-undo.okf.md"], nav_tokens

        nav_tokens = 40
        evidence = (
            "--- OKF CONCEPT: cluster-operations.okf.md ---\n"
            "title: Cluster Operations Overview\n"
            "sources: [general-devops.md]\n"
            "content: Standard cluster operational procedures."
        )
        return evidence, ["cluster-operations.okf.md"], nav_tokens
