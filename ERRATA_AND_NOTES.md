# Post-Submission Audit Errata & Planned Revision Notes (`v1.0.1` -> `v1.1.0`)

During internal post-submission verification of the initially submitted manuscript and replication archive (`v1.0.0`), the research team identified several discrepancies that require synchronized updates to **both** the manuscript text/tables and the underlying CSV tables. To avoid breaking arithmetic parity with the initially submitted manuscript during editorial intake, these record-level edits are **not** silently applied in `v1.0.1`; instead, they are logged transparently below and queued for synchronized release (`v1.1.0`) during editorial return or peer-review revision.

## 1. Study-Level Accuracy Medians in Section 7.2
- **Archive recomputation (`accuracy_extracts_n113.csv`, `verify_manuscript_numbers.py`)**: Computing per-study medians first and then the median across studies yields **`OA = 0.850`** (`k = 15`), **`Kappa = 0.710`** (`k = 7`), **`F-score = 0.8085`** (`k = 6`), and **out-of-sample `R² = 0.744`** (`k = 15`).
- **Initial manuscript text (§7.2)**: Reported `OA = 0.865`, `Kappa = 0.695`, `F-score = 0.819`, and `R² = 0.744`.
- **Planned action (`v1.1.0`)**: Update the three summary medians in §7.2 of the manuscript to `0.850`, `0.710`, and `0.809` (`0.8085`) so text and verification script match exactly.

## 2. Geographic Classification Erratum (`Z103`) & Sensitivity Impact
- **Identified error**: Study `Z103` (Xi et al., 2025, DOI `10.18306/dlkxjz.2025.11.005`, Beijing case study) was inadvertently assigned `region_group = INT` instead of `CN` in `coding_table_n451.csv`.
- **Sensitivity check**: Correcting `Z103` alone shifts regional counts from `128 CN / 318 INT` to `129 CN / 317 INT`, China vitality share from `75.8%` to `75.2%`, international efficiency share from `73.3%` to `73.2%`, and Holm-adjusted significant contrasts from `19/40` to `20/40` (with the regional contrast for "no reported validation" shifting from adjusted `p = 0.121` to `p = 0.037`). Substantive conclusions remain unchanged.
- **Planned action (`v1.1.0`)**: Reclassify `Z103` to `CN` and refresh all linked manuscript percentages, Table 2–3 counts, and `china_vs_intl_fisher_holm_n40.csv` synchronously.

## 3. Cross-Table Validation Reconciliation (`N = 451` vs. `n = 58` Overlap) & Composition Note
- **Identified discrepancies**: Among the 22 studies overlapping `coding_table_n451.csv` and `deep58_methodological_appraisal.csv`, five pairs carry differing validation-tier tags (`S0103/Z103`, `S0177/V2-00016`, `S0214/Z214`, `S0291/V2-00095`, `S1843/Z1843`)—notably `Z214` (Xiao et al., 2025; coded `none` in `n451`/`n15` vs. `external` in `n58`) and `V2-00095` (Jin et al., 2023; coded `internal` in `n451` vs. `field` in `n58`).
- **Core vs. adjacent composition sensitivity**: Because Chinese (`32/128` core) and international (`205/318` core) studies differ in core/adjacent share, direct standardization narrows the regional vitality and efficiency gaps from ~37–41 percentage points to ~19 percentage points while preserving direction.
- **Planned action (`v1.1.0`)**: Complete unified full-text adjudication across all 22 overlapping studies, explicitly define the boundary between abstract-reported vs. full-text validation rates, and add the core/adjacent composition standardization sensitivity note to the Discussion.

## 4. Screening Workflow & AI-Assisted Extraction Disclosure Alignment
- **Archive provenance**: As transparently recorded in `coding_table_n451.csv` (`coding_workflow = assisted_title_abstract` for 429 records) and `stratified_verification_sample_n60.csv` (`coder = model_v2` for 57 records), large-language-model-assisted structured extraction was employed alongside author review during initial large-pool screening and title/abstract coding, in addition to DeepSeek language polishing.
- **Planned action (`v1.1.0`)**: Align Section 3.3–3.4, Supplementary Material S2, and PRISMA 2020 Items 8–9 of the manuscript with Elsevier's Generative AI and PRISMA 2020 guidelines to document the exact scope of automated assistance, author verification, and deduplication edge cases (`4,096` pre-screening reductions comprising `4,030` duplicate merges and `66` empty normalized-title skips, plus eligibility re-verification of 3–4 conference-proceedings candidates and 9 pending records).
