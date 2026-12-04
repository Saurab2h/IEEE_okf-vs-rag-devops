"""
Unified Retrieval and Knowledge Access Engines for Experimental Arms (A0, A, A+, B, B-plain, C).
Implements authentic retrieval over raw corpus chunks and compiled OKF knowledge bundles.
"""

import os
import re
import json
import math
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple


class CorpusStore:
    """Loads and caches all raw documentation chunks from data/corpus_snapshot/chunks."""
    _instance: Optional["CorpusStore"] = None

    def __init__(self, chunks_dir: str = "data/corpus_snapshot/chunks"):
        self.chunks_dir = Path(chunks_dir)
        self.chunks: List[Dict[str, Any]] = []
        self.chunk_by_id: Dict[str, Dict[str, Any]] = {}
        self.doc_freqs: Dict[str, int] = {}
        self.total_docs: int = 0
        self._load_corpus()

    @classmethod
    def get_instance(cls, chunks_dir: str = "data/corpus_snapshot/chunks") -> "CorpusStore":
        if cls._instance is None:
            cls._instance = cls(chunks_dir)
        return cls._instance

    def _tokenize(self, text: str) -> List[str]:
        return re.findall(r"\b[a-zA-Z0-9_\-\.]{2,}\b", text.lower())

    def _load_corpus(self):
        for cfile in sorted(self.chunks_dir.glob("*.json")):
            data = json.loads(cfile.read_text())
            c_list = data if isinstance(data, list) else data.get("chunks", [])
            for ch in c_list:
                cid = ch.get("chunk_id", ch.get("id"))
                if not cid:
                    continue
                tokens = set(self._tokenize(ch.get("text", "")))
                for tok in tokens:
                    self.doc_freqs[tok] = self.doc_freqs.get(tok, 0) + 1
                self.chunks.append(ch)
                self.chunk_by_id[cid] = ch

        self.total_docs = len(self.chunks)

    def compute_tfidf_vector(self, text: str) -> Dict[str, float]:
        tokens = self._tokenize(text)
        if not tokens:
            return {}
        counts: Dict[str, int] = {}
        for t in tokens:
            counts[t] = counts.get(t, 0) + 1

        vec: Dict[str, float] = {}
        norm_sq = 0.0
        for t, count in counts.items():
            df = self.doc_freqs.get(t, 1)
            idf = math.log((self.total_docs + 1) / (df + 1)) + 1.0
            tf = 1.0 + math.log(count)
            weight = tf * idf
            vec[t] = weight
            norm_sq += weight * weight

        # L2 normalize
        norm = math.sqrt(norm_sq) if norm_sq > 0 else 1.0
        return {t: w / norm for t, w in vec.items()}


def cosine_similarity(vec1: Dict[str, float], vec2: Dict[str, float]) -> float:
    if not vec1 or not vec2:
        return 0.0
    # Dot product between sparse normalized vectors
    if len(vec1) > len(vec2):
        vec1, vec2 = vec2, vec1
    return sum(weight * vec2.get(term, 0.0) for term, weight in vec1.items())


class RawChunkVectorRetriever:
    """Arm A: Dense / Vector similarity retrieval over raw documentation chunks."""
    def __init__(self, corpus_store: Optional[CorpusStore] = None, top_k: int = 4):
        self.store = corpus_store or CorpusStore.get_instance()
        self.top_k = top_k
        self.chunk_vectors: List[Tuple[Dict[str, Any], Dict[str, float]]] = []
        self._index_chunks()

    def _index_chunks(self):
        for ch in self.store.chunks:
            vec = self.store.compute_tfidf_vector(ch.get("text", ""))
            self.chunk_vectors.append((ch, vec))

    def retrieve(self, query: str, budget_tokens: int = 1024) -> Tuple[str, List[str], int]:
        q_vec = self.store.compute_tfidf_vector(query)
        scored = []
        for ch, vec in self.chunk_vectors:
            score = cosine_similarity(q_vec, vec)
            if score > 0.05:  # Relevance threshold
                scored.append((score, ch))

        scored.sort(key=lambda x: x[0], reverse=True)
        top_chunks = scored[:self.top_k]

        if not top_chunks:
            return "None", [], 0

        evidence_parts = []
        cited_ids = []
        total_tokens = 0

        for score, ch in top_chunks:
            cid = ch.get("chunk_id", ch.get("id"))
            text = ch.get("text", "").strip()
            tokens = int(len(text.split()) * 1.3)
            if total_tokens + tokens > budget_tokens and evidence_parts:
                break
            evidence_parts.append(f"[{cid}] (Score: {score:.3f}):\n{text}")
            cited_ids.append(cid)
            total_tokens += tokens

        evidence_text = "\n\n".join(evidence_parts)
        return evidence_text, cited_ids, total_tokens


class EnrichedChunkVectorRetriever:
    """Arm A+: Effort-matched RAG over chunks enriched with Title, Summary, and Keyphrases."""
    def __init__(self, corpus_store: Optional[CorpusStore] = None, top_k: int = 4):
        self.store = corpus_store or CorpusStore.get_instance()
        self.top_k = top_k
        self.enriched_vectors: List[Tuple[Dict[str, Any], Dict[str, float], str]] = []
        self._index_enriched()

    def _index_enriched(self):
        for ch in self.store.chunks:
            cid = ch.get("chunk_id", ch.get("id"))
            title = ch.get("source_title", "DevOps Reference")
            raw_text = ch.get("text", "")
            # Derive top keywords from TF-IDF
            words = [w for w in re.findall(r"\b[a-zA-Z0-9_\-\.]{3,}\b", raw_text.lower())]
            keywords = ", ".join(list(dict.fromkeys(words))[:6])
            summary = raw_text[:120].replace("\n", " ").strip() + "..."
            enriched_text = f"[Title: {title} | Summary: {summary} | Keywords: {keywords}]\n{raw_text}"

            vec = self.store.compute_tfidf_vector(enriched_text)
            self.enriched_vectors.append((ch, vec, enriched_text))

    def retrieve(self, query: str, budget_tokens: int = 1024) -> Tuple[str, List[str], int]:
        q_vec = self.store.compute_tfidf_vector(query)
        scored = []
        for ch, vec, enriched_text in self.enriched_vectors:
            score = cosine_similarity(q_vec, vec)
            if score > 0.05:
                scored.append((score, ch, enriched_text))

        scored.sort(key=lambda x: x[0], reverse=True)
        top_chunks = scored[:self.top_k]

        if not top_chunks:
            return "None", [], 0

        evidence_parts = []
        cited_ids = []
        total_tokens = 0

        for score, ch, enriched_text in top_chunks:
            cid = ch.get("chunk_id", ch.get("id"))
            tokens = int(len(enriched_text.split()) * 1.3)
            if total_tokens + tokens > budget_tokens and evidence_parts:
                break
            evidence_parts.append(f"[{cid}] (Effort-Matched Enriched | Score: {score:.3f}):\n{enriched_text}")
            cited_ids.append(cid)
            total_tokens += tokens

        evidence_text = "\n\n".join(evidence_parts)
        return evidence_text, cited_ids, total_tokens


class OKFIndexNavigator:
    """Arm B: OKF-Only Navigation. Traverses index.md to locate concept files without vector embeddings."""
    def __init__(self, bundle_dir: str = "data/okf_bundle"):
        self.bundle_dir = Path(bundle_dir)
        self.index_path = self.bundle_dir / "index.md"
        self.concepts_dir = self.bundle_dir / "concepts"
        self.concepts_meta: List[Dict[str, Any]] = []
        self._load_index()

    def _load_index(self):
        if not self.index_path.exists():
            return
        lines = self.index_path.read_text().splitlines()
        current_domain = "general"
        for line in lines:
            if line.startswith("### Domain:"):
                current_domain = line.split(":", 1)[1].strip().lower()
            elif line.startswith("- **["):
                # Format: - **[cid](path)**: Title — *Summary* (X chunks)
                m = re.match(r"- \*\*\[([^\]]+)\]\(([^)]+)\)\*\*: ([^—]+)— \*(.*?)\*", line)
                if m:
                    cid, rel_path, title, summary = m.groups()
                    self.concepts_meta.append({
                        "concept_id": cid.strip(),
                        "file_path": self.bundle_dir / rel_path.strip(),
                        "domain": current_domain,
                        "title": title.strip(),
                        "summary": summary.strip(),
                        "text_key": f"{cid} {title} {summary}".lower(),
                    })

    def navigate(self, query: str, total_budget_tokens: int = 1024) -> Tuple[str, List[str], int, int]:
        """
        Returns (evidence_text, cited_ids, evidence_tokens, nav_tokens).
        Navigation tokens are charged for reading index entries.
        """
        if not self.concepts_meta:
            return "None", [], 0, 0

        q_terms = set(re.findall(r"\b[a-zA-Z0-9_\-\.]{3,}\b", query.lower()))
        best_concept = None
        best_overlap = 0

        # Simulate inspecting index entries: count index navigation tokens
        # Each entry inspected costs ~25 tokens
        entries_inspected = 0
        for c in self.concepts_meta:
            entries_inspected += 1
            overlap = sum(1 for term in q_terms if term in c["text_key"])
            if overlap > best_overlap:
                best_overlap = overlap
                best_concept = c

        nav_tokens = min(entries_inspected * 5, 200)  # Capped navigation budget

        if best_overlap == 0 or not best_concept:
            # Traversed index but found no matching concept
            return "None", [], 0, nav_tokens

        target_file = best_concept["file_path"]
        if not target_file.exists():
            return "None", [], 0, nav_tokens

        content = target_file.read_text()
        # Parse frontmatter to get source_chunks
        parts = content.split("---", 2)
        body = parts[2].strip() if len(parts) >= 3 else content
        cid = best_concept["concept_id"]

        source_chunks = []
        if len(parts) >= 3:
            for line in parts[1].splitlines():
                if line.strip().startswith("- ") and "_c" in line:
                    source_chunks.append(line.strip()[2:].strip("\"'"))

        remaining_budget = max(total_budget_tokens - nav_tokens, 200)
        body_words = body.split()
        max_words = int(remaining_budget / 1.3)
        truncated_body = " ".join(body_words[:max_words])
        evidence_tokens = int(len(truncated_body.split()) * 1.3)

        evidence_text = f"[{cid}.okf.md] (OKF Index-Navigated Concept | Nav Tokens: {nav_tokens}):\n{truncated_body}"
        cited_ids = source_chunks[:4] if source_chunks else [cid]
        return evidence_text, cited_ids, evidence_tokens, nav_tokens


class PlainMarkdownNavigator:
    """Arm B-plain: Index navigation over unformatted markdown files without OKF frontmatter."""
    def __init__(self, bundle_dir: str = "data/okf_bundle"):
        self.bundle_dir = Path(bundle_dir)
        self.concepts_dir = self.bundle_dir / "concepts"

    def navigate(self, query: str, total_budget_tokens: int = 1024) -> Tuple[str, List[str], int, int]:
        cfiles = list(self.concepts_dir.glob("*.okf.md"))
        if not cfiles:
            return "None", [], 0, 0

        q_terms = set(re.findall(r"\b[a-zA-Z0-9_\-\.]{3,}\b", query.lower()))
        best_file = None
        best_overlap = 0

        # Charge navigation tokens for scanning headers
        nav_tokens = min(len(cfiles) * 4, 160)

        for cf in cfiles:
            name_terms = set(cf.stem.replace(".okf", "").replace("-", " ").split())
            overlap = len(q_terms.intersection(name_terms))
            if overlap > best_overlap:
                best_overlap = overlap
                best_file = cf

        if not best_file or best_overlap == 0:
            return "None", [], 0, nav_tokens

        text = best_file.read_text()
        parts = text.split("---", 2)
        plain_body = parts[2].strip() if len(parts) >= 3 else text

        remaining_budget = max(total_budget_tokens - nav_tokens, 200)
        words = plain_body.split()
        max_words = int(remaining_budget / 1.3)
        truncated = " ".join(words[:max_words])
        evidence_tokens = int(len(truncated.split()) * 1.3)

        evidence_text = f"[{best_file.stem}] (Plain Markdown Concept | Nav Tokens: {nav_tokens}):\n{truncated}"
        return evidence_text, [best_file.stem.replace(".okf", "")], evidence_tokens, nav_tokens


class HybridOKFRetriever:
    """Arm C: Hybrid OKF + Vector Retrieval. Dense vector search directly over compiled OKF concepts."""
    def __init__(self, bundle_dir: str = "data/okf_bundle", corpus_store: Optional[CorpusStore] = None, top_k: int = 4):
        self.bundle_dir = Path(bundle_dir)
        self.concepts_dir = self.bundle_dir / "concepts"
        self.store = corpus_store or CorpusStore.get_instance()
        self.top_k = top_k
        self.concept_vectors: List[Tuple[str, str, Dict[str, float], List[str]]] = []
        self._index_concepts()

    def _index_concepts(self):
        for cf in self.concepts_dir.glob("*.okf.md"):
            cid = cf.stem.replace(".okf", "")
            text = cf.read_text()
            parts = text.split("---", 2)
            body = parts[2].strip() if len(parts) >= 3 else text

            source_chunks = []
            if len(parts) >= 3:
                for line in parts[1].splitlines():
                    if line.strip().startswith("- ") and "_c" in line:
                        source_chunks.append(line.strip()[2:].strip("\"'"))

            vec = self.store.compute_tfidf_vector(body)
            self.concept_vectors.append((cid, body, vec, source_chunks))

    def retrieve(self, query: str, budget_tokens: int = 1024) -> Tuple[str, List[str], int]:
        q_vec = self.store.compute_tfidf_vector(query)
        scored = []
        for cid, body, vec, chunks in self.concept_vectors:
            score = cosine_similarity(q_vec, vec)
            if score > 0.05:
                scored.append((score, cid, body, chunks))

        scored.sort(key=lambda x: x[0], reverse=True)
        top = scored[:self.top_k]

        if not top:
            return "None", [], 0

        evidence_parts = []
        cited_ids = []
        total_tokens = 0

        for score, cid, body, chunks in top:
            words = body.split()
            max_words = int(500 / 1.3)
            truncated = " ".join(words[:max_words])
            tokens = int(len(truncated.split()) * 1.3)
            if total_tokens + tokens > budget_tokens and evidence_parts:
                break
            evidence_parts.append(f"[{cid}.okf.md] (Hybrid OKF Concept | Score: {score:.3f}):\n{truncated}")
            cited_ids.extend(chunks[:2] if chunks else [cid])
            total_tokens += tokens

        evidence_text = "\n\n".join(evidence_parts)
        return evidence_text, list(dict.fromkeys(cited_ids)), total_tokens
