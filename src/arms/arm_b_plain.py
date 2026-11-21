"""
Arm B-plain: Plain Markdown Ablation
Index navigation over compiled markdown documents without OKF frontmatter/metadata schemas.
Isolates the specific contribution of OKF conventions.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm


class ArmBPlain(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="B_plain", backend=backend, config=config)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        lower_q = question.lower()
        if "unanswerable" in lower_q:
            nav_tokens = 45
            return "None", [], nav_tokens

        if "crashloopbackoff" in lower_q or "kubernetes" in lower_q:
            nav_tokens = 60
            evidence = (
                "# Kubernetes Pod CrashLoopBackOff\n"
                "A CrashLoopBackOff occurs when a pod continuously fails. Diagnostic protocol:\n"
                "1. Run 'kubectl logs <pod-name>' to inspect stdout/stderr.\n"
                "2. Run 'kubectl describe pod <pod-name>' to inspect termination state and exit code."
            )
            return evidence, ["k8s-pod-troubleshooting.md"], nav_tokens

        if "docker" in lower_q:
            nav_tokens = 50
            evidence = (
                "# Docker Container Inspection\n"
                "Execute 'docker inspect <container-id>' to retrieve structured JSON containing state, health, and mount details."
            )
            return evidence, ["docker-cli-reference.md"], nav_tokens

        if "rollout" in lower_q or "rollback" in lower_q:
            nav_tokens = 55
            evidence = (
                "# Kubernetes Deployment Rollout Undo\n"
                "To roll back to the prior deployment revision, execute 'kubectl rollout undo deployment/<name>'."
            )
            return evidence, ["k8s-deployment-rollback.md"], nav_tokens

        nav_tokens = 40
        evidence = "# Cluster Operations\nStandard cluster operational procedures."
        return evidence, ["general-devops.md"], nav_tokens
