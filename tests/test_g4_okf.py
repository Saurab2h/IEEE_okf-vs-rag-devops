"""
Unit tests for Gate G4: OKF Compiler, Validator, and Linter.
"""

import tempfile
from pathlib import Path
from src.okf.compiler import OKFCompiler
from src.okf.validator import OKFValidator
from src.okf.linter import OKFLinter


def test_okf_compiler_and_validator():
    with tempfile.TemporaryDirectory() as tmpdir:
        compiler = OKFCompiler(output_dir=tmpdir)
        cpath = compiler.compile_concept(
            concept_id="k8s-pod-lifecycle",
            title="Kubernetes Pod Lifecycle & Shutdown",
            domain="kubernetes",
            body_markdown="## Overview\nPods follow a graceful termination sequence.\n```yaml\ngracePeriod: 30\n```\n",
            source_chunks=["k8s-pod-001_c0001", "k8s-pod-001_c0002"],
        )
        assert cpath.exists()

        validator = OKFValidator()
        valid, errs, meta = validator.validate_file(cpath)
        assert valid, f"Validation errors: {errs}"
        assert meta["concept_id"] == "k8s-pod-lifecycle"
        assert meta["domain"] == "kubernetes"
        assert len(meta["source_chunks"]) == 2

        # Index compilation & validation
        compiler.compile_index([{
            "concept_id": "k8s-pod-lifecycle",
            "title": "Kubernetes Pod Lifecycle",
            "domain": "kubernetes",
            "summary": "Graceful termination and pod states",
            "source_chunks": ["k8s-pod-001_c0001"],
        }])
        
        b_valid, b_errs, b_stats = validator.validate_bundle(Path(tmpdir))
        assert b_valid, f"Bundle errors: {b_errs}"
        assert b_stats["valid_concepts"] == 1


def test_okf_linter():
    with tempfile.TemporaryDirectory() as tmpdir:
        compiler = OKFCompiler(output_dir=tmpdir)
        cpath = compiler.compile_concept(
            concept_id="docker-network",
            title="Docker Networking",
            domain="docker",
            body_markdown="## Overview\nBridge and overlay networks.\n```bash\ndocker network ls\n```\n",
            source_chunks=["docker-net-001"],
        )
        linter = OKFLinter(max_body_tokens=500)
        valid, warnings = linter.lint_file(cpath)
        assert valid, f"Linter warnings: {warnings}"
