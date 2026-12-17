# Data Dictionary and Codebook

## General Conventions

Every tabular file is UTF-8 encoded CSV with English column headers. The Chinese titles and journal names are retained verbatim as recorded from the CNKI metadata to enable unambiguous tracing of cited papers. Of the 451 studies, 429 were coded from titles and abstracts and 22 from full texts, so that validation rates calculated from abstract coding are lower bounds, and this is why the archive also includes the 15-study open access full text re-coding check and the 58-study full text appraisal matrix. One study in the 58-study sample (S6614) was reclassified from an external tag to internal validation for Table 4 and Fig. 7a, and that decision is explicitly logged in the adjudication column.

---

## 1. `01_search_strategies/`

### `prisma_s_search_log.csv` (12 rows)
| Column | Description |
|---|---|
| `query_id` | Query identifier (`W1`, `W2`, `WB`, `S1`, `SB`, `Q-OA`, `Q-S2`, `C1`, `C2`, `C4`, `CIT-B`, `CIT-F`) |
| `database` | Source bibliographic database or citation-chasing channel |
| `interface` | Platform or REST API endpoint |
| `search_date` | Execution date (`YYYY-MM-DD`) |
| `search_fields` | Indexed fields queried |
| `limits_applied` | Date range, document types, and journal index limits |
| `hits_reported` | Raw hits reported by the platform |
| `records_retained` | Valid unique records exported into the screening pool (0 for count-only sensitivity checks) |
| `notes` | Execution and pagination audit remarks |

### `benchmark_recall_diagnostic.csv` (43 rows)
| Column | Description |
|---|---|
| `bench_id` | Benchmark study identifier |
| `doi`, `lang`, `year`, `title` | Bibliographic identifiers (`en` or `zh`) |
| `scope`, `scope_note` | Eligibility benchmark status (`in`, `border`, `out`) and scope rationale |
| `wos_indexed`, `wos_W1`, `sco_indexed`, `sco_S1_sim`, `oa`, `s2`, `cnki_hit`, `any_hit` | Per-database retrieval indicators (`True`/`False`) |
| `miss_reason`, `diagnostic_note` | Retrieval outcome and query-block gap diagnosis |

---

## 2. `02_screening_and_verification/`

### `prisma_2020_flow_counts.csv` (18 rows)
Exact step-by-step PRISMA 2020 record counts from initial database retrieval (9,707) through deduplication (5,611), title screening (-3,700 -> 1,911), title-and-abstract screening (-1,456 -> 455), pending full texts (9), coding-stage duplicates (5), database includes (441), and author-library additions (+10 of 29 unique) to N = 451.

### `author_library_screening_n30.csv` (30 rows)
Candidate records from the curated author reference library (`library_id`, `year`, `title`, `venue`, `tier`, `concept`, `decision`, `exclusion_reason`, `duplicate_note`). One duplicate with the database corpus (`Z1839` = `V2-05552`) is explicitly flagged, yielding 29 unique library records and 10 unique includes.

### `coding_stage_duplicates.csv` (6 rows)
Cross-database and cross-source duplicate pairs deduplicated at the coding merge stage (`removed_id`, `retained_id`, `duplicate_basis`).

### `pending_fulltext_adjudication_n9.csv` (9 rows)
Records awaiting full-text access or publication-type verification (`record_id`, `year`, `title`, `venue`, `doi`, `access_status`, `provisional_status`, `notes`). Excluded from the N = 451 main tally.

### `stratified_verification_sample_n60.csv` (60 rows)
Stratified random verification sample drawn from N = 451 by region group and relevance tier (`seed = 20261115`), containing bibliographic identifiers, baseline coded fields (`scale`, `concept`, `dim_potential`, `dim_vitality`, `dim_efficiency`, `data`, `method_family`, `method_main`, `validation`, `output`), and the originating extraction tag (`coder`: `model_v2` = 57 LLM-assisted title/abstract extractions; `v1` = 3 baseline full-text entries, retained verbatim for provenance transparency).

### `oa_fulltext_validation_audit_n15.csv` (15 rows)
Full-text validation audit on the 15 open-access papers within the 60-record sample (`record_id`, `doi`, `abstract_coded_validation`, `fulltext_coded_validation`, `fulltext_evidence_note`), used to quantify underestimation of validation reporting in abstracts (9/15 validated; 2/15 = 13.3% field/external, 95% Wilson CI 3.7%–37.9%).

---

## 3. `03_coding_and_appraisal/`

### `coding_table_n451.csv` (451 rows x 26 columns)
| Column | Values / Description |
|---|---|
| `id`, `v1_id` | Study ID in v2 corpus (`V2-xxxxx` or `Zxxx`) and optional v1 crosswalk ID |
| `source`, `source_channel` | Originating database combination and channel (`database_search` or `author_library`) |
| `status`, `tier` | Inclusion status (`include`) and relevance tier (`core` or `adjacent`) |
| `year`, `title`, `venue`, `doi` | Publication metadata (two 2027 volume-assigned articles are pooled in 2026 for temporal summaries) |
| `region_group`, `country` | Study geography (`CN`, `INT`, or blank if unspecified; Hong Kong, Macao, and Taiwan are grouped under China per standard reporting convention) |
| `scale` | Spatial analysis unit (`store`, `parcel`, `district`, `city`) |
| `concept` | Semicolon-delimited target concepts (`vacancy`, `decline`, `vitality`, `efficiency`, `mismatch`) |
| `dim_potential`, `dim_vitality`, `dim_efficiency` | Binary indicators (`0`/`1`) for the three PVE framework dimensions |
| `data` | Semicolon-delimited data sources (`survey`, `admin`, `POI`, `phone`, `SVI`, `platform`, `rent`, `transaction`, `landuse`, `census`, `RS`, `NTL`, `socialmedia`, `storefront`, `other`) |
| `method_family`, `method_main`, `algorithm` | Analytical family (`index`, `spatial_stat`, `regression`, `ML`, `CV`, `GNN_MLLM`, `causal`, `qualitative`, `efficiency_model`, `other`), primary family, and reported algorithm text |
| `validation` | Highest coded validation tier (`none`, `internal`, `field`, `external`) |
| `output`, `metric` | Identification output form and extracted summary metrics where reported |
| `coding_basis`, `coding_workflow` | Coding source (`abstract`, `title`, `fulltext`) and workflow (`manual_fulltext` = 22 full-text coded entries; `assisted_title_abstract` = 429 LLM-assisted structured title/abstract extractions subject to author verification; retained verbatim for methodological transparency) |

### `china_vs_intl_fisher_holm_n40.csv` (40 rows)
Two-sided Fisher's exact tests and Holm-Bonferroni adjusted p-values comparing Chinese (`n <= 128`) and international (`n <= 318`) studies across 40 concept, PVE dimension, scale, validation, data-source, and method-family indicators (19/40 significant at Holm p < 0.05).

### `data_method_combinations_upset.csv` (20 rows)
Top 20 data-source combinations and counts used in Fig. 6b (`data_combination`, `study_count`, `n_data_types`).

### `deep58_methodological_appraisal.csv` (58 rows x 24 columns)
Structured full-text appraisal table covering the 58 in-depth empirical studies (`study_id`, `citation`, `year`, `journal`, `doi`, `sample_group` [`direct`/`method`], `in_n451_corpus` [`True` = 22 studies overlapping `N = 451`; `False` = 36 external method-transfer studies], `operationalization_type` [`O1`–`O8`], `pipeline_archetype` [`A`–`H`], `aims`, `temporal_design`, `target_concept`, `dim_potential`, `dim_vitality`, `dim_efficiency`, `indicator_weighting`, `rule_type`, `rule_justified` [`partly`/`no`/`not_applicable`], `validation_type`, `n_figures`, `open_data` [`yes`/`partial`/`no`], `open_code` [`yes`/`no`], `named_software_tools`, `adjudication_note`).

### `deep58_figure_audit_n540.csv` (540 rows x 9 columns)
Figure-level visual evidence audit across the 57 illustrated full-text studies (`study_id`, `citation`, `pipeline_archetype`, `operationalization_type`, `figure_id`, `chart_type`, `evidence_function`, `shows_uncertainty`, `spatial_unit`).

### `deep58_software_mentions.csv` (25 rows)
Aggregated counts of named GIS, statistical, ML/DL, and map API tools extracted across the 58 full-text studies (`tool_key`, `tool_name`, `category`, `study_count`, `study_ids`). Twenty-one studies name no specific tool (`unspecified`).

### `accuracy_extracts_n113.csv` (113 rows x 11 columns)
Reported quantitative accuracy metrics across 40 of the 58 full-text studies (11 inside `N = 451`, 29 external transfer studies): `study_id`, `citation`, `archetype_code`, `validation_type`, `metric_class` (`OA`, `Kappa`, `F`, `R2`, `AUC`, `mAP`, `mIoU`, `Recall`), `metric_value`, `out_of_sample`, `is_transfer`, `in_n451_corpus`, `evidence_tier` (`0` = in-sample/unspecified, `1` = internal holdout/CV, `2` = field check, `3` = external/transfer), and `metric_note`.

---

## 4. `04_bibliometrics/`

- `w1r_wos_accession_numbers_n564.txt`: 564 Web of Science Core Collection `UT` accession numbers comprising the `W1-R` corpus (200 core + 364 peripheral; 563 with identifiable author addresses).
- `w1r_country_nodes_n64.csv` & `w1r_country_edges_n126.csv`: Country/region node attributes (64 units) and co-authorship link weights (126 edges) for Fig. 3a.
- `vosviewer_keywords_*` (`n = 66`, occurrence >= 7, 5 clusters): VOSviewer 1.6.21 derived keyword node/link CSVs and native `.txt` map/network files for Fig. 4a.
- `fig4b_cocited_refs_n158_nodes.csv` (158 co-cited references, citations >= 9; top node `Jacobs J (1961)` with 120 citations), `fig4b_cocited_refs_n9_clusters.csv` (9 clusters, modularity `Q = 0.811`, silhouette `S = 0.296`), and native VOSviewer files `vosviewer_cocited_refs_n158_map.txt` & `vosviewer_cocited_refs_n158_network.txt` for Fig. 4b. (Replaces the mismatched 159-node/2-cluster raw DOI export shipped in `v1.0.0`.)
