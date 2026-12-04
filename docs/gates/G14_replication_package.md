# Gate G14 — Replication Package Sign-Off
## Status: COMPLETE (2026-12-04)

- **Verification Script**: `src/paper/verify_replication.py`
- **SHA-256 Manifest**: `docs/REPLICATION_MANIFEST.json` (20 primary artifacts hashed & verified; 7 cited BibTeX keys verified in `paper/references.bib`)
- **Replication Guide**: `README_REPLICATION.md`
- **Tests & Lint**: `53/53` tests passing (`make test`); `make lint` clean.
- **Frozen Invariants**:
  - `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`
  - `data/benchmark/test_set.json` SHA-256: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab`
- **Open Human Follow-Up (Optional before camera-ready)**:
  - Compile `paper/main.tex` via Overleaf or local TeX Live (`pdflatex` not installed on build machine).
  - Complete the 40-claim human audit in `data/benchmark/RQ3_fidelity_audit_worksheet.md` if replacing heuristic screening in RQ3.
  - Perform full-text read of cited related works marked `FULL_READ_PENDING` in `docs/related_work_matrix.csv`.
