# Changelog

All notable changes to this replication archive are documented transparently in this file. Historical release tags are never deleted or force-pushed.

## [v1.0.1] - 2026-12-17

Technical packaging, cross-table integrity, and reproducibility maintenance release following internal post-submission quality audit. **The `N = 451` corpus inclusion set, regional counts (`128 CN / 318 INT / 5 unspecified`), and provenance fields (`coding_workflow`, `coder`) are intentionally left unchanged from `v1.0.0`** so that this release maintains exact arithmetic parity with the initially submitted manuscript while correcting confirmed packaging and export defects. Items requiring synchronized manuscript text and count updates are logged openly in [`ERRATA_AND_NOTES.md`](./ERRATA_AND_NOTES.md) for `v1.1.0` during editorial review/revision.

### Fixed
- **`03_coding_and_appraisal/deep58_methodological_appraisal.csv`**: Corrected the `in_n451_corpus` boolean flag from an export error (`58 True`) to the exact manuscript-reported composition (`22 True` overlapping `N = 451`, `36 False` external method-transfer studies), restoring 100% foreign-key consistency with `accuracy_extracts_n113.csv` across all 40 studies / 113 rows.
- **`04_bibliometrics/` (Fig. 4b co-citation network)**: Replaced the mismatched `159`-node / `2`-cluster raw-DOI export in `v1.0.0` (which erroneously mapped Jacobs 1961 to a 1962 book-review DOI `10.2307/794509`) with the exact Fig. 4b `158`-node, `9`-cluster (`Q = 0.811`, `S = 0.296`, top node `Jacobs J (1961)`, 120 citations) node, cluster, and VOSviewer map/network files (`fig4b_cocited_refs_n158_nodes.csv`, `fig4b_cocited_refs_n9_clusters.csv`, `vosviewer_cocited_refs_n158_map.txt`, `vosviewer_cocited_refs_n158_network.txt`).
- **`01_search_strategies/`**: Added the three standalone `.txt` query files referenced in Supplementary Material S1 (`query_wos_core_v2.txt`, `query_scopus_v2.txt`, `query_cnki_zh_v2.txt`) matching `SEARCH_STRATEGIES.md` verbatim.
- **`03_coding_and_appraisal/accuracy_extracts_n113.csv`**: Corrected `S0113` (`Hu & Zhuang, 2024`, value `0.698`) `metric_class` from `mAP` to `mIoU`, matching its own `metric_note` and original source paper.
- **`03_coding_and_appraisal/data_method_combinations_upset.csv`**: Fixed 7 misaligned `n_data_types` counts so every row matches the semicolon-delimited data-type count in `data_combination`.
- **`03_coding_and_appraisal/coding_table_n451.csv`**: Corrected two pure bibliographic string typos (`V2-00142` missing title words `"success and"`; `V2-02355` DOI hyphen-to-underscore casing `10.5209/rev_AGUC.2015.v35.n1.48969`) without altering any analytical variable, count, or provenance column.
- **`05_scripts/verify_manuscript_numbers.py`**: Added strict cross-table assertions verifying `deep58` (`22 True / 36 False`), `deep58 <-> n113` foreign-key parity, UpSet `n_data_types` counts, presence of all five `.txt` query files, Fig. 4b `158`-node/`9`-cluster tables, and 4-decimal `F-score = 0.8085` printout.
- **`05_scripts/plot_analytical_panels.py`**: Updated Panel 7b title to accurately reflect the 4 plotted metric classes (`81 extracts, 33 studies`) and expanded y-axis range to `(0.0, 1.05)` so low out-of-sample `R²` points are not clipped.
- **`05_scripts/compute_intercoder_agreement.py`**: Added duplicate-ID guards and unmatched-ID reporting prior to one-to-one merges.
- **`README.md` & `DATA_DICTIONARY.md`**: Clarified exact DOI coverage (`407/451` with DOIs; `44/451` traceable via full bibliographic metadata), updated bibliometric and `deep58` descriptions, and explicitly documented provenance columns (`coding_workflow`, `coder`).

## [v1.0.0] - 2026-12-16
- Initial 38-file replication archive frozen and published concurrently with initial manuscript submission (preserved unmodified as tag `v1.0.0`).
