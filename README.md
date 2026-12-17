# Replication Archive: Potential, Vitality, and Efficiency in Designating Inefficient Commercial Land

## Overview

This dataset contains search strings, screening counts, attribute coding matrices, purposive full-text appraisal tables, inputs to the construction of the bibliometric network analysis, and Python scripts for verification purposes in relation to the review article titled Potential, vitality, and efficiency: An analytical framework, evidentiary audit, and governance pathway for designating inefficient commercial land in urban renewal. Systematic search across five databases on 5 November 2026 returned 9,707 records (5,611 unique) that yielded 451 included empirical studies (441 from systematic database searches and 10 from the curated author library), 58 purposive full-text appraisal studies, and a bibliometric network set of 564 records from Web of Science.

## Licensing, Copyright, and Double-Blind Compliance

As publisher agreements forbid redistribution of article PDFs and raw data dumps from Web of Science, Scopus and CNKI, these have not been included in this folder. However, every included record is traceable for independent verification: 407 of the 451 studies carry DOIs (with the remaining 44 traceable via exact title, journal, year, and database channel), all 564 bibliometric records are indexed by Web of Science UT accession numbers, exact Boolean strings for all five databases are recorded in `01_search_strategies/`, derived coding sheets and VOSviewer network files are provided, and standalone Python scripts reproduce headline counts and verification panels. Author names, institutional details, grant codes and local directory paths have been removed from all files for double-blind review.

## Repository Layout

| Path | Contents | Records / Scope |
|---|---|---|
| `01_search_strategies/` | Exact five-database Boolean strings (`SEARCH_STRATEGIES.md` and standalone `.txt` query files for WoS, Scopus, OpenAlex, Semantic Scholar, and CNKI), PRISMA-S execution log, and benchmark recall diagnostic | 5 databases; 43 benchmark records (10/14 in-scope English recall) |
| `02_screening_and_verification/` | Eligibility protocol (`SCREENING_PROTOCOL.md`), PRISMA 2020 flow counts, author-library screening table, coding-stage duplicates, pending full-text records, 60-record stratified verification sample, and 15-study open-access full-text validation audit | 9,707 -> 5,611 -> 451; n = 60 sample; n = 15 OA check; n = 9 pending |
| `03_coding_and_appraisal/` | Main coded corpus (`coding_table_n451.csv`), 40-indicator China vs. international Fisher + Holm tests, UpSet data-source combinations, 58-study full-text appraisal matrix, 540-figure visual audit, software mentions, and 113 extracted accuracy scores | N = 451; n = 58 studies; 540 figures; 113 accuracy values |
| `04_bibliometrics/` | 564 Web of Science UT accession numbers (`W1-R`), 64-country collaboration nodes and 126 edges, VOSviewer keyword network (66 nodes), and Fig. 4b reference co-citation inputs (158 nodes, 9 clusters, Q = 0.811, S = 0.296) | n = 564 WoS records; 64 countries/regions; 158 co-cited references |
| `05_scripts/` | Standalone Python scripts for reproducing manuscript counts & cross-table checks, generating verification panels, and computing inter-coder agreement on user-supplied dual-coder tables | Python 3.10+ (`pandas`, `numpy`, `scipy`, `matplotlib`) |
| `DATA_DICTIONARY.md` | Column-level codebook covering every CSV and text file in the archive | All tables |
| `CHANGELOG.md` | Version history preserving the `v1.0.0` initial-submission snapshot and logging `v1.0.1` packaging and cross-table corrections | `v1.0.0` -> `v1.0.1` |
| `ERRATA_AND_NOTES.md` | Transparent post-submission audit notes and queued items scheduled for synchronized revision (`v1.1.0`) | Peer-review errata log |
| `LICENSE` | Dual license: MIT for Python scripts; CC BY 4.0 for derived tables and documentation | Code + Data |

## Quick Start

Install the minimal Python dependencies and run the verification script from the repository root:

```bash
pip install -r requirements.txt
python 05_scripts/verify_manuscript_numbers.py
```

The verification script recomputes and asserts PRISMA flow arithmetic, corpus totals, China vs. international PVE shares, all 40 Fisher's exact and Holm-Bonferroni contrasts, AI adoption rates, validation tiers across N = 451, n = 15, and n = 58, decision-rule justification counts, 540-figure visual audit totals, study-level accuracy medians, benchmark recall, and bibliometric corpus counts directly from the CSV tables.

To generate portable verification panels from the CSV tables into `./reproduced_outputs/`:

```bash
python 05_scripts/plot_analytical_panels.py
```

To compute Cohen's kappa and raw percent agreement on user-supplied dual-coder CSV files (standalone utility; dual-coder raw sheets are not bundled in this release):

```bash
python 05_scripts/compute_intercoder_agreement.py coder1.csv coder2.csv scale validation dim_potential dim_vitality dim_efficiency
```

## Versioning and Audit Transparency

Release `v1.0.0` is preserved unmodified in Git history as the exact 38-file archive submitted alongside the initial manuscript. Release `v1.0.1` resolves technical packaging, cross-table key, and bibliometric export discrepancies identified during internal quality auditing without altering the `N = 451` initial-submission corpus counts. Known manuscript-to-archive refinements queued for synchronized revision during peer review (`v1.1.0`) are documented openly in [`CHANGELOG.md`](./CHANGELOG.md) and [`ERRATA_AND_NOTES.md`](./ERRATA_AND_NOTES.md).
