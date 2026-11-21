"""
Unit tests for LLM Backend and deterministic on-disk response caching.
"""

import tempfile
import pytest
from pathlib import Path
from src.arms.backend import MockBackend, compute_cache_key


def test_cache_key_deterministic():
    key1 = compute_cache_key("model_v1", "What is Kubernetes?", {"temp": 0.0})
    key2 = compute_cache_key("model_v1", "What is Kubernetes?", {"temp": 0.0})
    key3 = compute_cache_key("model_v1", "What is Kubernetes?", {"temp": 0.7})
    assert key1 == key2
    assert key1 != key3


def test_mock_backend_caching():
    with tempfile.TemporaryDirectory() as tmpdir:
        backend = MockBackend(cache_dir=tmpdir, model_name="mock-test", model_digest="sha256:test")

        prompt = "How to inspect a pod in Kubernetes?"
        
        # First call: cache miss
        res1 = backend.generate(prompt)
        assert res1.cached is False
        assert len(res1.text) > 0
        assert res1.total_tokens > 0

        # Second call: cache hit
        res2 = backend.generate(prompt)
        assert res2.cached is True
        assert res2.text == res1.text
        assert res2.total_tokens == res1.total_tokens
        assert res2.latency_s == 0.0


def test_cache_persistence_across_instances():
    with tempfile.TemporaryDirectory() as tmpdir:
        backend1 = MockBackend(cache_dir=tmpdir, model_name="mock-test", model_digest="sha256:test")
        prompt = "Explain Docker rollback."
        res1 = backend1.generate(prompt)
        assert res1.cached is False

        # Create new instance with same cache_dir
        backend2 = MockBackend(cache_dir=tmpdir, model_name="mock-test", model_digest="sha256:test")
        res2 = backend2.generate(prompt)
        assert res2.cached is True
        assert res2.text == res1.text
