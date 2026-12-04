"""Unit tests for Gate G13 programmatic paper-assets generation."""

import re
from pathlib import Path

from src.paper.generate_assets import generate_all_assets


def test_paper_assets_generated_and_macros_match(tmp_path):
    res = generate_all_assets(out_dir=tmp_path)
    expected = {
        "macros.tex",
        "table_rq1_static.tex",
        "table_rq1_stats.tex",
        "table_rq2_freshness.tex",
        "table_g12_audit.tex",
        "fig_rq1_claim_recall.png",
        "fig_rq1_claim_recall.pdf",
        "fig_rq2_staleness.png",
        "fig_rq2_staleness.pdf",
        "fig_rq4_breakeven.png",
        "fig_rq4_breakeven.pdf",
    }
    assert expected.issubset(set(res["generated_files"]))

    macros_text = (tmp_path / "macros.tex").read_text()
    defined = set(re.findall(r"\\newcommand\{\\([A-Za-z0-9]+)\}", macros_text))

    main_text = Path("paper/main.tex").read_text()
    # Every custom macro defined in macros.tex should be valid LaTeX; check all \Llama/\Qwen/\RQ/\GTwelve/\NTestItems/\NAnswerable/\NUnanswerable used in main.tex are defined
    used = set(re.findall(r"\\((?:Llama|Qwen|RQ|GTwelve|NTestItems|NAnswerable|NUnanswerable)[A-Za-z0-9]*)\{\}", main_text))
    missing = used - defined
    assert not missing, f"Undefined macros in paper/main.tex: {missing}"
