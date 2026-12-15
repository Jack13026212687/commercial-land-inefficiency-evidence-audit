# PRISMA-S Search Strategies (Executed 5 November 2026)

## Search Design Overview

The literature search was performed on November 5, 2026 across five bibliographic databases covering the years from 2000 to 2026: OpenAlex, Semantic Scholar, Web of Science Core Collection (SCI-EXPANDED, SSCI and ESCI), Scopus and CNKI (Peking University Core Journal, CSSCI, CSCD). A four-block Boolean logic of search terms relating to commercial space, utilization-state indicators, measurement or geospatial methods and urban context was adopted in the four international databases (with a three-block equivalent in CNKI; see Section 5). The journal articles and reviews were retrieved at the time of search, and the review articles were excluded during screening but retained for citation tracking. The benchmarking test against 14 English reference studies in scope yielded a retrieval rate of 10 out of 14.

---

## 1. Web of Science Core Collection (`W1`)

- **Interface**: Web of Science Core Collection Advanced Search
- **Editions**: `SCI-EXPANDED`, `SSCI`, `ESCI` (conference proceedings and A&HCI excluded)
- **Limits**: Publication Years `2000–2026`; Document Types = `Article`, `Review Article`, `Early Access`
- **Hits / Exported**: `1,742` / `1,742`

```text
TS=("commercial space*" OR "commercial land*" OR "commercial street*" OR "commercial district*" OR "commercial cent*" OR "commercial area*" OR "commercial propert*" OR "commercial real estate" OR "commercial corridor*" OR "commercial facilit*" OR retail* OR "shopping mall*" OR "shopping cent*" OR "shopping street*" OR storefront* OR "high street*" OR "main street*" OR "business district*" OR shops) AND TS=(inefficien* OR underutili* OR "under-utili*" OR underused OR "under-used" OR vacan* OR declin* OR vitality OR "land use efficien*" OR "land-use efficien*" OR renewal OR regenerat* OR redevelop* OR mismatch* OR closure* OR abandon* OR idle OR "dead mall*" OR obsolescen* OR resilien*) AND TS=(identif* OR mapping OR measur* OR assess* OR evaluat* OR "machine learning" OR "deep learning" OR GIS OR "remote sensing" OR "street view*" OR POI OR "point* of interest" OR "mobile phone*" OR "big data" OR "night* light*" OR "social media" OR "computer vision" OR "neural network*" OR "random forest*" OR "large language model*" OR "vision language model*" OR "foundation model*" OR spatial*) AND TS=(urban OR city OR cities OR street* OR neighbo$rhood* OR downtown OR "town cent*" OR "city cent*" OR metropol*)
```

---

## 2. Scopus (`S1`)

- **Interface**: Scopus Advanced Document Search
- **Limits**: `PUBYEAR > 1999`; `DOCTYPE(ar) OR DOCTYPE(re)`; `SRCTYPE(j)`
- **Hits / Valid Exported**: `2,063` / `2,061`

```text
TITLE-ABS-KEY("commercial space*" OR "commercial land*" OR "commercial street*" OR "commercial district*" OR "commercial cent*" OR "commercial area*" OR "commercial propert*" OR "commercial real estate" OR "commercial corridor*" OR "commercial facilit*" OR retail* OR "shopping mall*" OR "shopping cent*" OR "shopping street*" OR storefront* OR "high street*" OR "main street*" OR "business district*" OR shops) AND TITLE-ABS-KEY(inefficien* OR underutili* OR "under-utili*" OR underused OR "under-used" OR vacan* OR declin* OR vitality OR "land use efficien*" OR "land-use efficien*" OR renewal OR regenerat* OR redevelop* OR mismatch* OR closure* OR abandon* OR idle OR "dead mall*" OR obsolescen* OR resilien*) AND TITLE-ABS-KEY(identif* OR mapping OR measur* OR assess* OR evaluat* OR "machine learning" OR "deep learning" OR gis OR "remote sensing" OR "street view*" OR poi OR "point* of interest" OR "mobile phone*" OR "big data" OR "night* light*" OR "social media" OR "computer vision" OR "neural network*" OR "random forest*" OR "large language model*" OR "vision language model*" OR "foundation model*" OR spatial*) AND TITLE-ABS-KEY(urban OR city OR cities OR street* OR neighborhood* OR neighbourhood* OR downtown OR "town cent*" OR "city cent*" OR metropol*) AND PUBYEAR > 1999 AND (DOCTYPE(ar) OR DOCTYPE(re)) AND SRCTYPE(j)
```

---

## 3. OpenAlex (`Q-OA`)

- **Interface**: OpenAlex REST API (`/works`)
- **Field & Filters**: `title_and_abstract.search`; `publication_year:2000-2026`; `type:article|review`
- **Hits / Unique Exported**: `3,566` / `3,560`
- **Exact Query File**: [`query_openalex_en_v2.txt`](./query_openalex_en_v2.txt)

---

## 4. Semantic Scholar (`Q-S2`)

- **Interface**: Semantic Scholar Graph API (`/paper/search/bulk`)
- **Filters**: `publicationTypes=JournalArticle,Review`; `year=2000-2026`
- **Hits / Unique Exported**: `2,274` / `2,274`
- **Exact Query File**: [`query_semantic_scholar_v2.txt`](./query_semantic_scholar_v2.txt)

---

## 5. CNKI (`C1`, `C2`, and `C4`)

- **Interface**: CNKI Academic Journals Professional Search (`kns.cnki.net`)
- **Structure note**: Unlike the four international databases (which use four Boolean blocks), the CNKI queries combine three Boolean blocks (commercial object, utilization state, and method/data) because urban context is embedded in the Chinese commercial-land search terms.
- **Limits**: `2000–2026`; `C1` = all journals (`174` hits, count only); `C2` & `C4` = Peking University Core + CSSCI + CSCD indexed journals (`68 + 2 = 70` exported)
- **Export reconciliation across all five databases**: Platform-reported hits across `W1` (`1,742`), `S1` (`2,063`), `Q-OA` (`3,566`), `Q-S2` (`2,274`), and `CNKI C2+C4` (`70`) totaled `9,715`; after `2` unparsed Scopus CSV rows and `6` OpenAlex pagination rows, `9,707` valid records entered deduplication.

**Primary Chinese query (`C1` / `C2`):**
```text
SU=('商业空间'+'商业用地'+'商服用地'+'商业街'+'商业街区'+'步行街'+'商圈'+'商业中心'+'商业综合体'+'购物中心'+'零售'+'商铺'+'店铺'+'底商'+'沿街商业'+'商业设施'+'商业网点'+'实体商业') AND SU=('低效'+'闲置'+'空置'+'空铺'+'衰退'+'衰败'+'活力'+'存量'+'城市更新'+'更新改造'+'再开发'+'土地利用效率'+'集约利用'+'错配'+'关店'+'韧性') AND SU=('识别'+'评价'+'测度'+'评估'+'诊断'+'机器学习'+'深度学习'+'街景'+'POI'+'兴趣点'+'手机信令'+'夜间灯光'+'夜光'+'大数据'+'遥感'+'GIS'+'空间分析'+'模型')
```

**Supplementary inefficient urban land branch (`C4`):**
```text
SU=('低效用地'+'城镇低效用地'+'低效建设用地'+'存量用地'+'低效空间'+'存量空间') AND SU=('商业'+'商服'+'零售'+'商办'+'商务') AND SU=('识别'+'评价'+'测度'+'评估'+'诊断')
```

See [`prisma_s_search_log.csv`](./prisma_s_search_log.csv) and [`benchmark_recall_diagnostic.csv`](./benchmark_recall_diagnostic.csv) for full execution logs and benchmark recall checks.
