"""Compute Cohen's kappa, percent agreement, and Wilson 95% confidence intervals."""
import sys
import math
from pathlib import Path
import pandas as pd


def cohen_kappa(a: list[str], b: list[str]) -> tuple[float, float]:
    n = len(a)
    if n == 0:
        return float("nan"), float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    cats = sorted(set(a) | set(b))
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    kappa = (po - pe) / (1.0 - pe) if pe < 1.0 else 1.0
    return po, kappa


def wilson_ci(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1.0 + z * z / n
    c = (p + z * z / (2.0 * n)) / d
    h = z * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / d
    return c - h, c + h


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python compute_intercoder_agreement.py coder1.csv coder2.csv [field1 field2 ...]")
        sys.exit(0)
    df1 = pd.read_csv(Path(sys.argv[1]))
    df2 = pd.read_csv(Path(sys.argv[2]))
    if df1["record_id"].duplicated().any() or df2["record_id"].duplicated().any():
        raise ValueError("Duplicate record_id values detected; deduplicate before computing agreement.")
    ids1, ids2 = set(df1["record_id"]), set(df2["record_id"])
    only1, only2 = len(ids1 - ids2), len(ids2 - ids1)
    if only1 or only2:
        print(f"Warning: unmatched record_id counts (coder1_only={only1}, coder2_only={only2}); computing on {len(ids1 & ids2)} shared records.")
    merged = df1.merge(df2, on="record_id", suffixes=("_1", "_2"), validate="one_to_one")
    fields = sys.argv[3:] or ["scale", "validation", "dim_potential", "dim_vitality", "dim_efficiency"]
    for f in fields:
        c1, c2 = f"{f}_1", f"{f}_2"
        if c1 not in merged.columns or c2 not in merged.columns:
            continue
        sub = merged[[c1, c2]].dropna()
        po, kap = cohen_kappa(sub[c1].astype(str).tolist(), sub[c2].astype(str).tolist())
        print(f"{f:18s}  n={len(sub):3d}  agreement={po:.3f}  kappa={kap:.3f}")


if __name__ == "__main__":
    main()
