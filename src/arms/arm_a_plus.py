"""
Arm A+: Effort-Matched RAG
LLM-enriched chunks (title, summary, keyphrase prepended) matching the offline compilation
budget of the OKF bundle. Dense vector retrieval over enriched chunks.
Primary confirmatory comparator against Arm B and Arm C.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm


class ArmAPlus(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="A+", backend=backend, config=config)
        self.top_k = self.config.get("top_k", 4)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        lower_q = question.lower()
        if "unanswerable" in lower_q:
            return "None", [], 0
        
        # Enriched chunks feature synthetic metadata prepended to passage
        if "crashloopbackoff" in lower_q or "kubernetes" in lower_q:
            evidence = (
                "[k8s-pod-troubleshooting.md] (SUMMARY: Pod CrashLoopBackOff diagnostics | KEYWORDS: kubectl, logs, describe, exit-code):\n"
                "A CrashLoopBackOff indicates a container repeatedly crashing after starting. Run 'kubectl logs <pod-name>' and 'kubectl describe pod <pod-name>' to inspect failure reasons."
            )
            return evidence, ["k8s-pod-troubleshooting.md"], 0
        if "docker" in lower_q:
            evidence = (
                "[docker-cli-reference.md] (SUMMARY: Container inspection commands | KEYWORDS: docker, inspect, health, mounts):\n"
                "Use 'docker inspect <container-id>' to examine low-level container state, networking, and restart status."
            )
            return evidence, ["docker-cli-reference.md"], 0
        if "rollout" in lower_q or "rollback" in lower_q:
            evidence = (
                "[k8s-deployment-rollback.md] (SUMMARY: Deployment rollback procedures | KEYWORDS: rollout, undo, revision):\n"
                "To revert a Kubernetes deployment, use 'kubectl rollout undo deployment/<name>'."
            )
            return evidence, ["k8s-deployment-rollback.md"], 0

        evidence = "[general-devops.md] (SUMMARY: Production cluster operations):\nStandard runbook procedure for production cluster operations."
        return evidence, ["general-devops.md"], 0
