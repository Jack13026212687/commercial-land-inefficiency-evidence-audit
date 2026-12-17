"""Generate portable verification panels directly from the replication CSV tables."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "reproduced_outputs"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def plot_temporal_trends(ct: pd.DataFrame) -> None:
    df = ct.copy()
    df["plot_year"] = df["year"].clip(upper=2026)
    df["rg_plot"] = df["region_group"].fillna("Unspecified")
    piv = df.pivot_table(index="plot_year", columns="rg_plot", values="id", aggfunc="count", fill_value=0)
    cols = [c for c in ["INT", "CN", "Unspecified"] if c in piv.columns]
    colors = {"INT": "#4C6A92", "CN": "#C75B39", "Unspecified": "#B8BEC6"}

    fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=300)
    bottom = np.zeros(len(piv))
    for c in cols:
        vals = piv[c].values
        ax.bar(piv.index, vals, bottom=bottom, label=c, color=colors[c], width=0.75)
        bottom += vals
    ax.set_xlabel("Publication year (2027 volume assignments pooled in 2026)")
    ax.set_ylabel("Included studies (n)")
    ax.set_title("Annual distribution of included studies (N = 451)")
    ax.legend(frameon=False, loc="upper left")
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / "panel_2b_annual_trends.png", dpi=300)
    plt.close(fig)


def plot_china_vs_intl_dimensions(ct: pd.DataFrame) -> None:
    cn = ct[ct["region_group"] == "CN"]
    intl = ct[ct["region_group"] == "INT"]
    dims = [("Potential", "dim_potential"), ("Vitality", "dim_vitality"), ("Efficiency", "dim_efficiency")]
    labels = [d[0] for d in dims]
    cn_vals = [100.0 * cn[c].mean() for _, c in dims]
    intl_vals = [100.0 * intl[c].mean() for _, c in dims]

    x = np.arange(len(labels))
    w = 0.34
    fig, ax = plt.subplots(figsize=(5.6, 3.6), dpi=300)
    b1 = ax.bar(x - w / 2, cn_vals, width=w, label=f"China (n = {len(cn)})", color="#C75B39")
    b2 = ax.bar(x + w / 2, intl_vals, width=w, label=f"International (n = {len(intl)})", color="#4C6A92")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=7.8)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 90)
    ax.set_ylabel("Share of studies measuring dimension (%)")
    ax.set_title("PVE dimension coverage: China vs. International studies")
    ax.legend(frameon=False)
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / "panel_3d_pve_divergence.png", dpi=300)
    plt.close(fig)


def plot_validation_tiers(ct: pd.DataFrame, oa15: pd.DataFrame, d58: pd.DataFrame) -> None:
    fams = ct["method_family"].fillna("").str.split(";").apply(lambda x: {t.strip() for t in x})
    ai = fams.apply(lambda s: bool(s & {"ML", "CV", "GNN_MLLM"}))
    levels = ["none", "internal", "field", "external"]
    colors = ["#CBD5E1", "#B9A8D8", "#8A6BBF", "#53318B"]

    def count_vec(series: pd.Series) -> list[int]:
        return [int((series == lv).sum()) for lv in levels]

    rows = [
        ("All included (N = 451)", count_vec(ct["validation"])),
        ("Non-AI methods (n = 383)", count_vec(ct.loc[~ai, "validation"])),
        ("AI methods (n = 68)", count_vec(ct.loc[ai, "validation"])),
        ("OA full-text check (n = 15)", count_vec(oa15["fulltext_coded_validation"])),
        ("Full-text sample (n = 58)", count_vec(d58["validation_type"])),
    ]

    fig, ax = plt.subplots(figsize=(7.6, 3.8), dpi=300)
    y_pos = np.arange(len(rows))[::-1]
    for y, (label, vec) in zip(y_pos, rows):
        total = sum(vec)
        left = 0.0
        for val, col in zip(vec, colors):
            pct = 100.0 * val / total
            if pct > 0:
                ax.barh(y, pct, left=left, height=0.58, color=col, edgecolor="white", linewidth=0.6)
                if pct >= 6.0:
                    txt_col = "white" if col == colors[-1] else "#1E293B"
                    ax.text(left + pct / 2, y, str(val), ha="center", va="center", fontsize=7.5, color=txt_col)
                left += pct
        fe = vec[2] + vec[3]
        ax.text(101.5, y, f"{100.0*fe/total:.1f}% ({fe}/{total})", va="center", fontsize=7.8, color="#53318B", fontweight="bold")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xlim(0, 124)
    ax.set_xlabel("Share of studies (%)")
    ax.set_title("Validation evidence gradient across abstract and full-text tiers")
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in colors]
    ax.legend(handles, ["None", "Internal", "Field verification", "External data"], frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.42, -0.25))
    fig.tight_layout()
    fig.savefig(OUT / "panel_7a_validation_tiers.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_accuracy_distributions(acc: pd.DataFrame) -> None:
    groups = [
        ("OA", acc[acc["metric_class"] == "OA"]),
        ("Kappa", acc[acc["metric_class"] == "Kappa"]),
        ("F-score", acc[acc["metric_class"] == "F"]),
        ("R^2 (OOS)", acc[(acc["metric_class"] == "R2") & (acc["out_of_sample"])]),
    ]
    fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=300)
    rng = np.random.default_rng(42)
    for idx, (label, sub) in enumerate(groups):
        vals = sub["metric_value"].values
        jitter = rng.uniform(-0.16, 0.16, size=len(vals))
        colors = ["#1D4ED8" if inc else "#94A3B8" for inc in sub["in_n451_corpus"]]
        markers = ["s" if tr else "o" for tr in sub["is_transfer"]]
        for xj, v, col, mk in zip(idx + jitter, vals, colors, markers):
            ax.scatter(xj, v, color=col, marker=mk, s=26, alpha=0.85, edgecolors="white", linewidths=0.4)
        med = sub.groupby("study_id")["metric_value"].median().median()
        ax.hlines(med, idx - 0.28, idx + 0.28, colors="#111827", linewidths=1.8)
        ax.text(idx, med + 0.025, f"{med:.3f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    n_pts = sum(len(g[1]) for g in groups)
    n_studies = len(set().union(*(set(g[1]["study_id"]) for g in groups)))
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([g[0] for g in groups])
    ax.set_ylim(0.0, 1.05)
    ax.set_ylabel("Reported metric value")
    ax.set_title(f"Reported predictive accuracy ({n_pts} OA/Kappa/F/OOS-R² extracts, {n_studies} studies)")
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.5)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUT / "panel_7b_accuracy_distributions.png", dpi=300)
    plt.close(fig)


def main() -> None:
    ct = pd.read_csv(ROOT / "03_coding_and_appraisal" / "coding_table_n451.csv")
    oa15 = pd.read_csv(ROOT / "02_screening_and_verification" / "oa_fulltext_validation_audit_n15.csv")
    d58 = pd.read_csv(ROOT / "03_coding_and_appraisal" / "deep58_methodological_appraisal.csv")
    acc = pd.read_csv(ROOT / "03_coding_and_appraisal" / "accuracy_extracts_n113.csv")

    plot_temporal_trends(ct)
    plot_china_vs_intl_dimensions(ct)
    plot_validation_tiers(ct, oa15, d58)
    plot_accuracy_distributions(acc)
    print(f"Saved 4 verification panels to {OUT}")


if __name__ == "__main__":
    main()
