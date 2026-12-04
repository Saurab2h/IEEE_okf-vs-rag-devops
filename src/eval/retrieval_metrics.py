"""
Retrieval Quality Metrics for Evaluating Knowledge Access in RAG and OKF Arms.
Measures retrieval performance independently of generation / LLM quality:
- Hit@1
- Hit@K
- Mean Reciprocal Rank (MRR)
- Passage Recall (fraction of required gold passages retrieved)
- Citation Fidelity (fraction of cited passages that were actually retrieved in evidence)
"""

from typing import Dict, List, Set


def calculate_retrieval_metrics(
    retrieved_ids: List[str],
    gold_passage_ids: List[str],
    top_k: int = 4,
) -> Dict[str, float]:
    """Calculate standalone retrieval quality metrics."""
    if not gold_passage_ids:
        # Unanswerable or item has no gold passage
        return {
            "hit_at_1": 0.0,
            "hit_at_k": 0.0,
            "mrr": 0.0,
            "passage_recall": 1.0 if not retrieved_ids else 0.0,
        }

    gold_set = set(gold_passage_ids)
    k_retrieved = retrieved_ids[:top_k]

    hit_at_1 = 1.0 if (k_retrieved and k_retrieved[0] in gold_set) else 0.0
    hit_at_k = 1.0 if any(rid in gold_set for rid in k_retrieved) else 0.0

    # Reciprocal Rank (first matching position)
    mrr = 0.0
    for rank, rid in enumerate(k_retrieved, 1):
        if rid in gold_set:
            mrr = 1.0 / rank
            break

    # Passage recall
    found = sum(1 for gid in gold_passage_ids if gid in k_retrieved)
    recall = found / len(gold_passage_ids)

    return {
        "hit_at_1": round(hit_at_1, 4),
        "hit_at_k": round(hit_at_k, 4),
        "mrr": round(mrr, 4),
        "passage_recall": round(recall, 4),
    }


def calculate_citation_fidelity(
    cited_ids: List[str],
    retrieved_ids: List[str],
) -> float:
    """Calculate Citation Fidelity: fraction of cited passages that were actually retrieved in evidence."""
    if not cited_ids:
        return 1.0  # Did not hallucinate citations
    retrieved_set = set(retrieved_ids)
    grounded = sum(1 for cid in cited_ids if cid in retrieved_set)
    return round(grounded / len(cited_ids), 4)
