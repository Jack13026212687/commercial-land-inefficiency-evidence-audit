"""Reproduce, recompute, and assert all headline counts and statistical tests from the CSV tables."""
from pathlib import Path
import math
import pandas as pd
import numpy as np
from scipy.stats import fisher_exact

ROOT = Path(__file__).resolve().parent.parent


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / denom
    return 100.0 * (center - half), 100.0 * (center + half)


def holm_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * pvals[idx])
        running_max = max(running_max, val)
        adj[idx] = running_max
    return adj


def verify_prisma_flow() -> None:
    pf = pd.read_csv(ROOT / "02_screening_and_verification" / "prisma_2020_flow_counts.csv")
    m = dict(zip(pf["item"], pf["count"]))
    db_sum = (
        m["Web of Science Core Collection (W1)"]
        + m["Scopus (S1)"]
        + m["OpenAlex (REST API)"]
        + m["Semantic Scholar (Bulk API)"]
        + m["CNKI (C2=68, C4=2)"]
    )
    assert db_sum == m["Total database records identified"] == 9707
    assert m["Total database records identified"] - m["Duplicates removed before screening"] == m["Unique database records screened"] == 5611
    assert m["Unique database records screened"] - m["Excluded at title screening stage"] == m["Records assessed by title and abstract"] == 1911
    assert m["Records assessed by title and abstract"] - m["Excluded at title-and-abstract stage (incl. second-round borderline review)"] == m["Database records remaining after abstract screening"] == 455
    assert m["Database records remaining after abstract screening"] - m["Pending full-text retrieval (not included in N=451)"] - m["Coding-stage duplicates removed"] == m["Included from database searches"] == 441
    assert m["Included from database searches"] + m["Included from curated author library"] == m["Total included empirical studies (N)"] == 451
    print("=== PRISMA 2020 Flow Arithmetic ===\n9,707 exported -> 5,611 unique -> 1,911 abstract-screened -> 455 -> 441 + 10 = 451 [OK]")


def recompute_fisher_holm(ct: pd.DataFrame) -> None:
    fh = pd.read_csv(ROOT / "03_coding_and_appraisal" / "china_vs_intl_fisher_holm_n40.csv")
    cn = ct[ct["region_group"] == "CN"]
    intl = ct[ct["region_group"] == "INT"]

    def count_indicator(df: pd.DataFrame, cat: str, ind: str) -> tuple[int, int]:
        if cat == "concept":
            s = df["concept"].fillna("").str.split(";").apply(lambda xs: ind in [t.strip() for t in xs])
            return int(s.sum()), len(df)
        if cat == "dim":
            if ind == "P":
                return int((df["dim_potential"] == 1).sum()), len(df)
            if ind == "V":
                return int((df["dim_vitality"] == 1).sum()), len(df)
            if ind == "E":
                return int((df["dim_efficiency"] == 1).sum()), len(df)
            if ind == "PVE":
                return int(((df["dim_potential"] == 1) & (df["dim_vitality"] == 1) & (df["dim_efficiency"] == 1)).sum()), len(df)
        if cat == "scale":
            return int((df["scale"] == ind).sum()), len(df)
        if cat == "val":
            if ind == "fe":
                return int(df["validation"].isin(["field", "external"]).sum()), len(df)
            return int((df["validation"] == ind).sum()), len(df)
        if cat == "data":
            sub = df[df["data"].notna()]
            s = sub["data"].str.split(";").apply(lambda xs: ind in [t.strip() for t in xs])
            return int(s.sum()), len(sub)
        if cat == "fam":
            sub = df[df["method_family"].notna()]
            s = sub["method_family"].str.split(";").apply(lambda xs: ind in [t.strip() for t in xs])
            return int(s.sum()), len(sub)
        raise ValueError(f"Unknown indicator {cat}:{ind}")

    pvals = []
    for _, row in fh.iterrows():
        kc, nc = count_indicator(cn, row["category"], row["indicator"])
        ki, ni = count_indicator(intl, row["category"], row["indicator"])
        assert (kc, nc, ki, ni) == (int(row["cn_count"]), int(row["cn_n"]), int(row["intl_count"]), int(row["intl_n"])), (
            f"Count mismatch on {row['category']}:{row['indicator']}"
        )
        _, p = fisher_exact([[kc, nc - kc], [ki, ni - ki]], alternative="two-sided")
        pvals.append(float(p))

    adj = holm_adjust(pvals)
    n_sig = sum(ph < 0.05 for ph in adj)
    assert len(fh) == 40 and n_sig == 19, f"Expected 19/40 Holm-significant, got {n_sig}"
    for ph_calc, ph_ref in zip(adj, fh["holm_p"]):
        assert abs(ph_calc - float(ph_ref)) < 0.002, f"Holm p mismatch: {ph_calc} vs {ph_ref}"
    print(f"\n=== China vs. International Contrast (Recomputed from N=451) ===\n40 two-sided Fisher tests recomputed; Holm-adjusted p < 0.05: {n_sig}/40 [OK]")


def main() -> None:
    verify_prisma_flow()

    ct = pd.read_csv(ROOT / "03_coding_and_appraisal" / "coding_table_n451.csv")
    n = len(ct)
    assert n == 451, f"Expected 451 rows, got {n}"

    rg = ct["region_group"].value_counts(dropna=False)
    n_cn, n_intl, n_na = int(rg["CN"]), int(rg["INT"]), int(ct["region_group"].isna().sum())
    assert (n_cn, n_intl, n_na) == (128, 318, 5)

    tier = ct["tier"].value_counts()
    assert (int(tier["core"]), int(tier["adjacent"])) == (240, 211)

    basis = ct["coding_basis"].value_counts()
    n_ta = int(basis.get("abstract", 0) + basis.get("title", 0))
    n_ft = int(basis.get("fulltext", 0))
    assert (n_ta, n_ft) == (429, 22)

    cn = ct[ct["region_group"] == "CN"]
    intl = ct[ct["region_group"] == "INT"]
    cn_v = round(100.0 * cn["dim_vitality"].mean(), 1)
    cn_p = round(100.0 * cn["dim_potential"].mean(), 1)
    cn_e = round(100.0 * cn["dim_efficiency"].mean(), 1)
    intl_e = round(100.0 * intl["dim_efficiency"].mean(), 1)
    intl_v = round(100.0 * intl["dim_vitality"].mean(), 1)
    intl_p = round(100.0 * intl["dim_potential"].mean(), 1)
    assert (cn_v, cn_p, cn_e) == (75.8, 53.1, 32.0)
    assert (intl_e, intl_v, intl_p) == (73.3, 38.4, 16.4)

    pe = int(((ct["dim_potential"] == 1) & (ct["dim_efficiency"] == 1)).sum())
    all3 = int(((ct["dim_potential"] == 1) & (ct["dim_vitality"] == 1) & (ct["dim_efficiency"] == 1)).sum())
    assert (pe, all3) == (58, 4)
    assert (round(100.0 * pe / n, 1), round(100.0 * all3 / n, 1)) == (12.9, 0.9)

    fams = ct["method_family"].fillna("").str.split(";").apply(lambda x: {t.strip() for t in x})
    ai = fams.apply(lambda s: bool(s & {"ML", "CV", "GNN_MLLM"}))
    ai_all = int(ai.sum())
    y24 = ct["year"] >= 2024
    ai_24 = int(ai[y24].sum())
    n_24 = int(y24.sum())
    assert (ai_all, ai_24, n_24) == (68, 48, 206)
    assert (round(100.0 * ai_all / n, 1), round(100.0 * ai_24 / n_24, 1)) == (15.1, 23.3)

    val_counts = ct["validation"].value_counts()
    n_none = int(val_counts["none"])
    n_int = int(val_counts["internal"])
    n_fe = int(val_counts["field"] + val_counts["external"])
    assert (n_none, n_int, n_fe) == (419, 23, 9)
    assert (round(100.0 * n_none / n, 1), round(100.0 * n_int / n, 1), round(100.0 * n_fe / n, 1)) == (92.9, 5.1, 2.0)

    print("\n=== Corpus Summary (N = 451) ===")
    print(f"Region split: China={n_cn}, International={n_intl}, Unspecified={n_na}")
    print(f"Relevance tier: Core={tier['core']}, Adjacent={tier['adjacent']}")
    print(f"Coding basis: Title/Abstract={n_ta}, Full text={n_ft}")
    print(f"China dimensions: V={cn_v:.1f}%, P={cn_p:.1f}%, E={cn_e:.1f}%")
    print(f"Intl  dimensions: E={intl_e:.1f}%, V={intl_v:.1f}%, P={intl_p:.1f}%")
    print(f"Both P and E: {pe}/{n} ({100*pe/n:.1f}%); All three P+V+E: {all3}/{n} ({100*all3/n:.1f}%)")
    print(f"AI methods overall: {ai_all}/{n} ({100*ai_all/n:.1f}%); 2024-2026: {ai_24}/{n_24} ({100*ai_24/n_24:.1f}%)")
    print(f"Coded validation: none={100*n_none/n:.1f}%, internal={100*n_int/n:.1f}%, field/external={100*n_fe/n:.1f}% ({n_fe}/{n})")

    recompute_fisher_holm(ct)

    oa15 = pd.read_csv(ROOT / "02_screening_and_verification" / "oa_fulltext_validation_audit_n15.csv")
    oa_val = int((oa15["fulltext_coded_validation"] != "none").sum())
    oa_fe = int(oa15["fulltext_coded_validation"].isin(["field", "external"]).sum())
    lo, hi = wilson_ci(oa_fe, len(oa15))
    assert (len(oa15), oa_val, oa_fe) == (15, 9, 2)
    assert (round(100.0 * oa_fe / 15, 1), round(lo, 1), round(hi, 1)) == (13.3, 3.7, 37.9)
    print(f"\n=== Open-Access Full-Text Check (n = 15) ===\nAny validation: {oa_val}/15; Field/external: {oa_fe}/15 ({100*oa_fe/15:.1f}%, 95% CI {lo:.1f}%-{hi:.1f}%) [OK]")

    d58 = pd.read_csv(ROOT / "03_coding_and_appraisal" / "deep58_methodological_appraisal.csv")
    assert len(d58) == 58
    assert int(d58["in_n451_corpus"].sum()) == 22, f"Expected 22 in_n451_corpus=True, got {d58['in_n451_corpus'].sum()}"
    assert int((~d58["in_n451_corpus"]).sum()) == 36, f"Expected 36 in_n451_corpus=False, got {(~d58['in_n451_corpus']).sum()}"
    n_rules = int((d58["rule_type"] != "none").sum())
    rj = d58[d58["rule_type"] != "none"]["rule_justified"].value_counts().to_dict()
    n_rel = int(d58["operationalization_type"].str.startswith("O5").sum())
    n_open_code = int((d58["open_code"] == "yes").sum())
    n_open_data_full = int((d58["open_data"] == "yes").sum())
    n_open_data_part = int((d58["open_data"] == "partial").sum())
    n_soft_unspec = int((d58["named_software_tools"] == "unspecified").sum())
    dv = d58["validation_type"].value_counts().to_dict()
    assert (n_rules, rj.get("partly", 0), rj.get("no", 0), rj.get("full", 0)) == (50, 31, 19, 0)
    assert (n_rel, n_open_code, n_open_data_full, n_open_data_part, n_soft_unspec) == (6, 5, 3, 31, 21)
    assert (dv["none"], dv["internal"], dv["field"], dv["external"]) == (13, 28, 6, 11)
    assert round(100.0 * (dv["field"] + dv["external"]) / 58, 1) == 29.3
    print("\n=== Purposive Full-Text Appraisal (n = 58) ===")
    print(f"Decision rules: {n_rules} (full=0, partly={rj['partly']}, none={rj['no']}); Relative benchmarks (O5): {n_rel}")
    print(f"Validation (Table 4 / Fig. 7a): none={dv['none']}, internal={dv['internal']}, field={dv['field']}, external={dv['external']} (field+ext=17/58 = 29.3%)")
    print(f"Open code: {n_open_code}/58; Open data: full={n_open_data_full}, partial={n_open_data_part}; Unspecified software: {n_soft_unspec}/58 [OK]")

    figs = pd.read_csv(ROOT / "03_coding_and_appraisal" / "deep58_figure_audit_n540.csv")
    n_figs = len(figs)
    n_fig_studies = int(figs["study_id"].nunique())
    n_val_fig = int((figs["evidence_function"] == "validation_groundtruth").sum())
    n_unc_fig = int((figs["evidence_function"] == "uncertainty_sensitivity").sum())
    n_cls_map = int((figs["chart_type"] == "classification_map").sum())
    n_cls_unc = int(figs[figs["chart_type"] == "classification_map"]["shows_uncertainty"].sum())
    assert (n_figs, n_fig_studies, n_val_fig, n_unc_fig, n_cls_map, n_cls_unc) == (540, 57, 25, 13, 59, 0)
    assert (round(100.0 * n_val_fig / 540, 1), round(100.0 * (n_val_fig + n_unc_fig) / 540, 1)) == (4.6, 7.0)
    print("\n=== Visual Evidence Audit (n = 540 figures, 57 studies) ===")
    print(f"Validation/ground-truth: {n_val_fig}/540 (4.6%); + uncertainty/sensitivity: {n_val_fig+n_unc_fig}/540 (7.0%); Classification maps with uncertainty: {n_cls_unc}/{n_cls_map} [OK]")

    acc = pd.read_csv(ROOT / "03_coding_and_appraisal" / "accuracy_extracts_n113.csv")
    assert len(acc) == 113 and acc["study_id"].nunique() == 40
    assert acc[acc["in_n451_corpus"]]["study_id"].nunique() == 11
    # Cross-table foreign-key check: deep58 in_n451_corpus must match accuracy_extracts_n113 on every study
    d58_map = dict(zip(d58["study_id"], d58["in_n451_corpus"]))
    for sid, flag in zip(acc["study_id"], acc["in_n451_corpus"]):
        assert sid in d58_map and bool(d58_map[sid]) == bool(flag), f"in_n451_corpus mismatch on {sid}"
    # Verify UpSet n_data_types integrity
    upset = pd.read_csv(ROOT / "03_coding_and_appraisal" / "data_method_combinations_upset.csv")
    for _, urow in upset.iterrows():
        expected_k = len([t for t in str(urow["data_combination"]).split(";") if t.strip()])
        assert int(urow["n_data_types"]) == expected_k, f"UpSet count mismatch on {urow['data_combination']}"
    oa_m = round(float(acc[acc["metric_class"] == "OA"].groupby("study_id")["metric_value"].median().median()), 3)
    kp_m = round(float(acc[acc["metric_class"] == "Kappa"].groupby("study_id")["metric_value"].median().median()), 3)
    f_raw = float(acc[acc["metric_class"] == "F"].groupby("study_id")["metric_value"].median().median())
    f_m = round(f_raw, 3)
    r2_oos_m = round(float(acc[(acc["metric_class"] == "R2") & (acc["out_of_sample"])].groupby("study_id")["metric_value"].median().median()), 3)
    assert (oa_m, kp_m, f_m, r2_oos_m) == (0.850, 0.710, 0.808, 0.744)
    print("\n=== Reported Accuracy Extracts (113 values, 40 studies, 11 in N=451) ===")
    print(f"Cross-table in_n451_corpus consistency (deep58 <-> n113): 40/40 studies, 113/113 rows [OK]")
    print(f"Study-median medians: OA={oa_m:.3f} (k=15), Kappa={kp_m:.3f} (k=7), F-score={f_raw:.4f} (k=6), R^2_oos={r2_oos_m:.3f} (k=15) [OK]")

    bd = pd.read_csv(ROOT / "01_search_strategies" / "benchmark_recall_diagnostic.csv")
    in_en = bd[(bd["scope"] == "in") & (bd["lang"] == "en")]
    hit_en = int(in_en["any_hit"].sum())
    assert (hit_en, len(in_en)) == (10, 14)
    print(f"\n=== Benchmark Recall ===\nIn-scope English benchmark recall: {hit_en}/{len(in_en)} [OK]")

    for qf in [
        "query_wos_core_v2.txt",
        "query_scopus_v2.txt",
        "query_openalex_en_v2.txt",
        "query_semantic_scholar_v2.txt",
        "query_cnki_zh_v2.txt",
    ]:
        assert (ROOT / "01_search_strategies" / qf).exists(), f"Missing search query file: {qf}"

    uts = [l.strip() for l in (ROOT / "04_bibliometrics" / "w1r_wos_accession_numbers_n564.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    cn_nodes = pd.read_csv(ROOT / "04_bibliometrics" / "w1r_country_nodes_n64.csv")
    kw_nodes = pd.read_csv(ROOT / "04_bibliometrics" / "vosviewer_keywords_nodes_n66.csv")
    ref_nodes = pd.read_csv(ROOT / "04_bibliometrics" / "fig4b_cocited_refs_n158_nodes.csv")
    ref_clus = pd.read_csv(ROOT / "04_bibliometrics" / "fig4b_cocited_refs_n9_clusters.csv")
    assert len(uts) == 564 and len(cn_nodes) == 64 and len(kw_nodes) == 66
    assert len(ref_nodes) == 158 and len(ref_clus) == 9
    assert ref_nodes.iloc[0]["label"] == "Jacobs J (1961)" and int(ref_nodes.iloc[0]["citations"]) == 120
    print(f"\n=== Bibliometrics (W1-R) ===\nWoS UT records: {len(uts)}; Countries/regions: {len(cn_nodes)}; Keywords (>=7): {len(kw_nodes)}; Fig. 4b co-cited refs: {len(ref_nodes)} nodes, {len(ref_clus)} clusters [OK]")
    print("\nALL MANUSCRIPT CHECKS AND RECOMPUTATIONS PASSED.")


if __name__ == "__main__":
    main()
