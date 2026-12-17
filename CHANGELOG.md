# Changelog

All notable technical updates to this replication archive are recorded below. Historical release tags (including `v1.0.0`) are preserved unmodified in Git history.

## [v1.0.2] - 2026-12-17
- Streamlined public documentation (`README.md`, `DATA_DICTIONARY.md`, `CHANGELOG.md`) to keep repository documentation focused on technical data schema and reproducibility instructions; moved internal working revision notes out of the public archive root.
- Preserved all `N = 451` corpus tables, provenance columns, verified cross-table keys, Fig. 4b `158`-node network files, and passing verification scripts identically to `v1.0.1`.

## [v1.0.1] - 2026-12-17
Technical packaging, cross-table integrity, and reproducibility maintenance release preserving exact `N = 451` corpus parity with initial submission (`v1.0.0`):
- **`03_coding_and_appraisal/deep58_methodological_appraisal.csv`**: Corrected `in_n451_corpus` flag (`22 True`, `36 False`), restoring 100% foreign-key consistency with `accuracy_extracts_n113.csv` (40/40 studies, 113/113 rows).
- **`04_bibliometrics/` (Fig. 4b)**: Supplied the exact `158`-node, `9`-cluster (`Q = 0.811`, `S = 0.296`, `Jacobs J (1961)` = 120 citations) co-citation node, cluster, and VOSviewer map/network files matching Fig. 4b.
- **`01_search_strategies/`**: Added standalone `.txt` query files (`query_wos_core_v2.txt`, `query_scopus_v2.txt`, `query_cnki_zh_v2.txt`) matching `SEARCH_STRATEGIES.md`.
- **`03_coding_and_appraisal/accuracy_extracts_n113.csv` & `data_method_combinations_upset.csv`**: Updated `S0113` `0.698` `metric_class` to `mIoU` (matching `metric_note`), corrected 7 `n_data_types` split counts, and fixed two bibliographic string typos (`V2-00142` title, `V2-02355` DOI).
- **`05_scripts/`**: Added cross-table and Fig. 4b assertions to `verify_manuscript_numbers.py`, refined Panel 7b axis/title in `plot_analytical_panels.py`, and added duplicate/unmatched-ID checks to `compute_intercoder_agreement.py`.

## [v1.0.0] - 2026-12-16
- Initial 38-file replication archive frozen and published concurrently with manuscript submission.
