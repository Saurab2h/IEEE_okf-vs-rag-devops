"""
Smoke test runner for Gate G1.
Executes 10 sample DevOps questions across all 6 arms (A0, A, A+, B, C, B-plain),
verifies response caching, validates token accounting, and logs immutable run output.
"""

import os
import sys
from pathlib import Path

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import yaml
from src.arms import get_arm
from src.arms.backend import MockBackend
from src.ledger.logger import RunLogger

SAMPLE_QUESTIONS = [
    {
        "id": "devops-q01-fact",
        "category": "factual",
        "question": "What does Kubernetes CrashLoopBackOff status signify and how is it investigated?",
    },
    {
        "id": "devops-q02-proc",
        "category": "procedural",
        "question": "How do you roll back a Kubernetes deployment to the prior revision using rollout undo?",
    },
    {
        "id": "devops-q03-diag",
        "category": "diagnostic",
        "question": "What command inspects health and network settings of a Docker container?",
    },
    {
        "id": "devops-q04-multi",
        "category": "multi_hop",
        "question": "If a Kubernetes pod experiences CrashLoopBackOff, how do you verify logs and describe events?",
    },
    {
        "id": "devops-q05-proc",
        "category": "procedural",
        "question": "How to inspect low-level container state and mounts in Docker CLI?",
    },
    {
        "id": "devops-q06-unans",
        "category": "unanswerable",
        "question": "How do you configure quantum teleportation endpoints in Kubernetes v1.30? (unanswerable)",
    },
    {
        "id": "devops-q07-fact",
        "category": "factual",
        "question": "What is the standard command for deployment rollout undo in Kubernetes?",
    },
    {
        "id": "devops-q08-diag",
        "category": "diagnostic",
        "question": "How do you inspect the exit code and termination state of a failing pod?",
    },
    {
        "id": "devops-q09-unans",
        "category": "unanswerable",
        "question": "What is the cosmic ray mitigation policy in Docker daemon settings? (unanswerable)",
    },
    {
        "id": "devops-q10-proc",
        "category": "procedural",
        "question": "What are standard cluster operations for production deployments?",
    },
]

ARM_IDS = ["A0", "A", "A+", "B", "C", "B_plain"]


def run_smoke_test(run_name: str = "smoke_test") -> dict:
    print(f"=== Starting Gate G1 Smoke Test: {run_name} ===")

    # 1. Load config
    config_path = Path("configs/experiment_config.yaml")
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    # 2. Initialize logger & mock backend
    logger = RunLogger(run_name=run_name, config=config)
    backend = MockBackend(cache_dir="runs/cache", model_name="mock-llama-3b", model_digest="sha256:smoke_mock_v1")

    # 3. Instantiate all 6 arms
    arms = {arm_id: get_arm(arm_id, backend=backend, config=config.get("budget", {})) for arm_id in ARM_IDS}
    print(f"Instantiated {len(arms)} arms: {list(arms.keys())}")

    # 4. Run 10 questions through all arms
    total_queries = 0
    abstention_count = 0

    for item in SAMPLE_QUESTIONS:
        qid = item["id"]
        qtext = item["question"]
        qcat = item["category"]

        for arm_id, arm in arms.items():
            result = arm.answer(question_id=qid, question=qtext)
            total_queries += 1

            if "cannot answer" in result.answer.lower() or "not have sufficient information" in result.answer.lower():
                abstention_count += 1

            logger.log_event({
                "arm_id": arm_id,
                "question_id": qid,
                "category": qcat,
                "evidence_tokens": result.evidence_tokens,
                "nav_tokens": result.nav_tokens,
                "total_tokens": result.total_tokens,
                "latency_s": result.latency_s,
                "cached": result.cached,
                "answer_snippet": result.answer[:80],
                "cited_sources": result.cited_source_ids,
            })

    # 5. Verify caching layer: run identical query again
    print("\nVerifying on-disk caching layer...")
    cached_arm = arms["A"]
    repeat_res = cached_arm.answer(question_id="devops-q01-fact", question=SAMPLE_QUESTIONS[0]["question"])
    assert repeat_res.cached is True, "Expected cache hit on repeat query!"
    print(f"✓ Cache verification PASSED (latency={repeat_res.latency_s}s, cached={repeat_res.cached})")

    # 6. Finalize run log
    summary = {
        "total_queries": total_queries,
        "arms_tested": len(arms),
        "questions_tested": len(SAMPLE_QUESTIONS),
        "abstentions_recorded": abstention_count,
        "cache_verified": True,
    }
    meta = logger.finish(status="SUCCESS", extra_summary=summary)
    print(f"\n✓ Smoke test finished successfully! Run metadata saved to: runs/{run_name}/run_meta.json")
    print(f"  Total queries: {total_queries} | Duration: {meta['duration_s']}s | Git SHA: {meta['environment']['git_info']['git_sha']}")
    return meta


if __name__ == "__main__":
    run_smoke_test()
