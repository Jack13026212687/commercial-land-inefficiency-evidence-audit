# Screening Protocol and Verification Workflow

## Screening Summary

9,707 exported database records (from 9,715 platform-reported hits after two unparsed Scopus CSV rows and six OpenAlex pagination rows) were de-duplicated by DOI and normalized title, resulting in 5,611 unique records screened under four inclusion criteria (I1-4) and five exclusion codes (E1-5). 3,700 out-of-scope studies were excluded at the title screen stage leaving 1,911 records to be screened at the title-and-abstract level. After initial and second round borderline review, 1,456 records were excluded, resulting in 455 records: nine records are pending full-text retrieval, five duplicates at the coding stage were removed, leaving 441 database studies plus ten unique studies from the author library (n = 29) (N = 451). A stratified sample of 60 records (seed = 20261115) and 15 open access full texts were audited to verify coding reliability.

---

## Eligibility Criteria

### Inclusion Rules (All Four Required)
- **I1 (Spatial object)**: Commercial space or land inside urban areas—retail, catering, commercial services, shopping malls or centers, commercial streets, high streets, town centers, storefronts, or commercial land/buildings. Mixed-use urban land studies qualify only when commercial land or space is analyzed as an explicit category.
- **I2 (Utilization state)**: Measures, identifies, maps, predicts, or explains commercial utilization status—inefficiency, underuse, vacancy/closure, decline/dead malls, commercial vitality/activity, commercial land-use efficiency or intensity, potential-realized mismatch, retail resilience, or renewal impacts on commercial areas.
- **I3 (Empirical basis)**: Examines a real urban area with identifiable data and analytical procedures (excluding purely conceptual, legal, or commentary pieces).
- **I4 (Publication type)**: Peer-reviewed journal article (excluding conference proceedings, book chapters, theses, editorials, and book reviews).

### Exclusion Codes (First Applicable Code Recorded)
- **E1**: Non-commercial urban space (residential, industrial-only, green space, transport, rural, or general city vitality without commercial isolation).
- **E2**: Commercial setting without utilization-state measurement (pure site selection, consumer behavior, firm marketing, supply chain, or shopping-center design).
- **E3**: Non-empirical work (reviews, conceptual essays, or policy commentary; review papers are retained separately for citation tracking only).
- **E4**: Non-urban or non-spatial analysis.
- **E5**: Other publication-type or scope exclusions (conference papers, theses, reports, or non-peer-reviewed notes).

### Relevance Tiering (Included Studies Only)
- **Core (`n = 240`)**: Studies directly targeting commercial inefficiency, vacancy/closure, decline, land-use efficiency, potential-output mismatch, or commercial renewal.
- **Adjacent (`n = 211`)**: Studies examining commercial vitality/activity or urban inefficient/idle land identification that explicitly includes commercial land.

---

## Associated Verification Files
- [`prisma_2020_flow_counts.csv`](./prisma_2020_flow_counts.csv)
- [`author_library_screening_n30.csv`](./author_library_screening_n30.csv)
- [`coding_stage_duplicates.csv`](./coding_stage_duplicates.csv)
- [`pending_fulltext_adjudication_n9.csv`](./pending_fulltext_adjudication_n9.csv)
- [`stratified_verification_sample_n60.csv`](./stratified_verification_sample_n60.csv)
- [`oa_fulltext_validation_audit_n15.csv`](./oa_fulltext_validation_audit_n15.csv)
