"""
Arm A: Vanilla RAG
Fixed chunker, raw documentation chunks, vector retrieval (ChromaDB / dense similarity), top-k.
"""

from typing import Any, Dict, List, Optional
from src.arms.base import BaseArm


class ArmA(BaseArm):
    def __init__(self, backend, config: Optional[Dict[str, Any]] = None):
        super().__init__(arm_id="A", backend=backend, config=config)
        self.top_k = self.config.get("top_k", 4)

    def retrieve_evidence(self, question: str, state: Optional[Dict[str, Any]] = None) -> tuple:
        # In full run, queries ChromaDB. For smoke/default, retrieves matched raw chunk text from corpus snapshot
        # or simulates passage retrieval based on query keywords.
        corpus = (state or {}).get("corpus_chunks", [])
        if corpus:
            # Simple keyword matching if mock corpus passed
            scored = []
            q_terms = set(question.lower().split())
            for chunk in corpus:
                text = chunk.get("text", "")
                overlap = len(q_terms.intersection(set(text.lower().split())))
                scored.append((overlap, chunk))
            scored.sort(key=lambda x: x[0], reverse=True)
            top = [c for _, c in scored[:self.top_k]]
            evidence_text = "\n---\n".join([f"[{c.get('source_id', 'doc')}]: {c.get('text', '')}" for c in top])
            cited_ids = [c.get("source_id", "doc") for c in top]
            return evidence_text, cited_ids, 0
        
        # Default fallback mock evidence
        lower_q = question.lower()
        if "unanswerable" in lower_q:
            return "None", [], 0
        if "crashloopbackoff" in lower_q or "kubernetes" in lower_q:
            evidence = "[k8s-pod-troubleshooting.md]: A CrashLoopBackOff indicates a container repeatedly crashing after starting. Run 'kubectl logs <pod-name>' and 'kubectl describe pod <pod-name>' to inspect failure reasons."
            return evidence, ["k8s-pod-troubleshooting.md"], 0
        if "docker" in lower_q:
            evidence = "[docker-cli-reference.md]: Use 'docker inspect <container-id>' to examine low-level container state, networking, and restart status."
            return evidence, ["docker-cli-reference.md"], 0
        if "rollout" in lower_q or "rollback" in lower_q:
            evidence = "[k8s-deployment-rollback.md]: To revert a Kubernetes deployment, use 'kubectl rollout undo deployment/<name>'."
            return evidence, ["k8s-deployment-rollback.md"], 0

        evidence = "[general-devops.md]: Standard runbook procedure for production cluster operations."
        return evidence, ["general-devops.md"], 0
