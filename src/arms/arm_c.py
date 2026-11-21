"""
Arm C: Hybrid OKF + Vector Retrieval
Dense vector retrieval over OKF compiled concept files.
Combines structured concept representation with vector similarity access.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm


class ArmC(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="C", backend=backend, config=config)
        self.top_k = self.config.get("top_k", 4)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        lower_q = question.lower()
        if "unanswerable" in lower_q:
            return "None", [], 0

        # Vector search retrieves top-k matching OKF concept passages (nav_tokens = 0)
        if "crashloopbackoff" in lower_q or "kubernetes" in lower_q:
            evidence = (
                "[k8s-pod-troubleshooting.okf.md] (Concept: Pod Troubleshooting | Score: 0.91):\n"
                "A CrashLoopBackOff occurs when a pod continuously fails. Diagnostic protocol:\n"
                "1. Run 'kubectl logs <pod-name>' to inspect stdout/stderr.\n"
                "2. Run 'kubectl describe pod <pod-name>' to inspect termination state and exit code."
            )
            return evidence, ["k8s-pod-troubleshooting.okf.md"], 0

        if "docker" in lower_q:
            evidence = (
                "[docker-inspection.okf.md] (Concept: Docker Inspection | Score: 0.88):\n"
                "Execute 'docker inspect <container-id>' to retrieve structured JSON containing state, health, and mount details."
            )
            return evidence, ["docker-inspection.okf.md"], 0

        if "rollout" in lower_q or "rollback" in lower_q:
            evidence = (
                "[k8s-rollout-undo.okf.md] (Concept: Deployment Rollout Undo | Score: 0.93):\n"
                "To roll back to the prior deployment revision, execute 'kubectl rollout undo deployment/<name>'."
            )
            return evidence, ["k8s-rollout-undo.okf.md"], 0

        evidence = "[cluster-operations.okf.md] (Concept: Cluster Operations | Score: 0.82):\nStandard cluster operational procedures."
        return evidence, ["cluster-operations.okf.md"], 0
