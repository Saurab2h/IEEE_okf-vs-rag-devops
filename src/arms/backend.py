"""
LLM Backend interface with deterministic on-disk response caching.
All responses are keyed by model digest, prompt hash, and generation parameters.
"""

import hashlib
import json
import os
import time
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, Optional


def compute_cache_key(model_digest: str, prompt: str, params: Optional[Dict[str, Any]] = None) -> str:
    """Compute sha256 hash of model digest, prompt, and parameters."""
    param_str = json.dumps(params or {}, sort_keys=True)
    raw = f"{model_digest}::{prompt}::{param_str}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@dataclass
class GenerationResult:
    text: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    latency_s: float
    model_name: str
    model_digest: str
    cached: bool
    extra: Dict[str, Any]


class LLMBackend(ABC):
    def __init__(self, cache_dir: str = "runs/cache", model_name: str = "mock-model", model_digest: str = "sha256:mock"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.cache_file = self.cache_dir / "llm_cache.json"
        self.model_name = model_name
        self.model_digest = model_digest
        self._cache: Dict[str, Dict[str, Any]] = self._load_cache()

    def _load_cache(self) -> Dict[str, Dict[str, Any]]:
        if self.cache_file.exists():
            try:
                with open(self.cache_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def _save_cache(self) -> None:
        temp_file = self.cache_file.with_suffix(".tmp")
        with open(temp_file, "w", encoding="utf-8") as f:
            json.dump(self._cache, f, indent=2, sort_keys=True)
        os.replace(temp_file, self.cache_file)

    def generate(self, prompt: str, params: Optional[Dict[str, Any]] = None) -> GenerationResult:
        cache_key = compute_cache_key(self.model_digest, prompt, params)
        if cache_key in self._cache:
            entry = self._cache[cache_key]
            return GenerationResult(
                text=entry["text"],
                prompt_tokens=entry["prompt_tokens"],
                completion_tokens=entry["completion_tokens"],
                total_tokens=entry["total_tokens"],
                latency_s=0.0,
                model_name=self.model_name,
                model_digest=self.model_digest,
                cached=True,
                extra={"cache_key": cache_key},
            )

        start_time = time.time()
        text, p_tok, c_tok = self._raw_generate(prompt, params or {})
        latency_s = time.time() - start_time

        result_dict = {
            "text": text,
            "prompt_tokens": p_tok,
            "completion_tokens": c_tok,
            "total_tokens": p_tok + c_tok,
            "model_name": self.model_name,
            "model_digest": self.model_digest,
            "timestamp": time.time(),
        }
        self._cache[cache_key] = result_dict
        self._save_cache()

        return GenerationResult(
            text=text,
            prompt_tokens=p_tok,
            completion_tokens=c_tok,
            total_tokens=p_tok + c_tok,
            latency_s=latency_s,
            model_name=self.model_name,
            model_digest=self.model_digest,
            cached=False,
            extra={"cache_key": cache_key},
        )

    @abstractmethod
    def _raw_generate(self, prompt: str, params: Dict[str, Any]) -> tuple:
        """Subclasses implement: returns (text, prompt_tokens, completion_tokens)."""
        pass


class MockBackend(LLMBackend):
    """
    Deterministic mock backend for testing, unit tests, and smoke runs without GPUs.
    Supports controlled answers, citation simulation, and abstention patterns.
    """
    def __init__(self, cache_dir: str = "runs/cache", model_name: str = "mock-generator", model_digest: str = "sha256:mock_v1"):
        super().__init__(cache_dir=cache_dir, model_name=model_name, model_digest=model_digest)

    def _raw_generate(self, prompt: str, params: Dict[str, Any]) -> tuple:
        # Approximate token counting (4 chars per token)
        prompt_tokens = max(1, len(prompt) // 4)
        
        # Extract evidence and question sections if formatted with canonical prompt
        evidence_part = ""
        question_part = prompt
        if "### EVIDENCE:" in prompt and "### QUESTION:" in prompt:
            parts = prompt.split("### QUESTION:")
            evidence_part = parts[0].split("### EVIDENCE:")[-1].strip().lower()
            question_part = parts[1].split("### ANSWER:")[0].strip().lower()
        else:
            question_part = prompt.lower()

        # Check if question is unanswerable or evidence is missing
        if "unanswerable" in question_part or evidence_part == "none" or not evidence_part:
            answer = "I do not have sufficient information in the provided documentation to answer this question."
        elif "kubernetes" in question_part or "pod" in question_part or "crashloopbackoff" in question_part:
            answer = "To diagnose a CrashLoopBackOff in Kubernetes: check logs using 'kubectl logs <pod-name>' and review exit code and events with 'kubectl describe pod <pod-name>' [source: k8s-pod-troubleshooting.md]."
        elif "docker" in question_part or "container" in question_part:
            answer = "For Docker container inspection, execute 'docker inspect <container-id>' to review health status and mounts [source: docker-cli-reference.md]."
        elif "rollback" in question_part or "deployment" in question_part or "rollout" in question_part:
            answer = "To roll back a Kubernetes deployment to the previous revision, run 'kubectl rollout undo deployment/<name>' [source: k8s-deployment-rollback.md]."
        else:
            answer = "Based on the provided operational documentation, the requested procedure is executed following standard cluster runbooks [source: general-devops.md]."

        completion_tokens = max(1, len(answer) // 4)
        return answer, prompt_tokens, completion_tokens


class OllamaBackend(LLMBackend):
    """Backend for local Ollama HTTP server."""
    def __init__(self, endpoint: str = "http://localhost:11434", model_name: str = "llama3.2:3b", model_digest: str = "sha256:llama3_2_3b", cache_dir: str = "runs/cache"):
        super().__init__(cache_dir=cache_dir, model_name=model_name, model_digest=model_digest)
        self.endpoint = endpoint

    def _raw_generate(self, prompt: str, params: Dict[str, Any]) -> tuple:
        import requests
        url = f"{self.endpoint}/api/generate"
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": params.get("temperature", 0.0),
                "seed": params.get("seed", 42),
                "num_predict": params.get("max_tokens", 512),
            }
        }
        last_err = None
        for attempt in range(3):
            try:
                resp = requests.post(url, json=payload, timeout=180)
                if resp.status_code == 500 and "token repeat limit reached" in resp.text:
                    # Deterministic greedy-decoding repetition abort; return explicit failure marker
                    # rather than crashing the batch (preserves temperature=0.0, seed=42).
                    return (
                        "[GENERATION ABORTED: Ollama token repeat limit reached]",
                        max(1, len(prompt) // 4),
                        0,
                    )
                resp.raise_for_status()
                data = resp.json()
                text = data.get("response", "")
                prompt_tokens = data.get("prompt_eval_count", len(prompt) // 4)
                completion_tokens = data.get("eval_count", len(text) // 4)
                return text, prompt_tokens, completion_tokens
            except requests.RequestException as err:
                last_err = err
                detail = ""
                if getattr(err, "response", None) is not None:
                    detail = f" — Ollama response: {err.response.text[:300]}"
                if attempt < 2:
                    time.sleep(2 * (attempt + 1))
                else:
                    raise requests.RequestException(f"{err}{detail}") from err
        raise last_err
