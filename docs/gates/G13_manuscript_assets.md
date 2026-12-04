# Gate G13 — Paper Manuscript & Automated Assets (`make paper-assets`)
## Status: COMPLETE (2026-12-04)

- **Asset Generator**: `src/paper/generate_assets.py` (wired to `make paper-assets`).
- **Generated Assets (`paper/generated/`)**:
  - `macros.tex` (all numeric claims programmatically injected from logged JSONs)
  - `table_rq1_static.tex`, `table_rq1_stats.tex`, `table_rq2_freshness.tex`, `table_g12_audit.tex`
  - `fig_rq1_claim_recall.{png,pdf}`, `fig_rq2_staleness.{png,pdf}`, `fig_rq4_breakeven.{png,pdf}`
- **Manuscript**: `paper/main.tex` (`IEEEtran` conference format) + `paper/references.bib` (grounded in `docs/related_work_matrix.csv`).
- **Verification**: `53/53` tests passing (`tests/test_paper_assets.py` verifies all 11 assets and every macro in `paper/main.tex`); `make lint` clean.
- **Note**: `pdflatex` is not installed in the local macOS environment; `paper/main.tex` is ready for Overleaf or local TeX Live compilation.
