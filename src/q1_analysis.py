import numpy as np
import pandas as pd


ROLE_ORDER = ["Data Scientist", "Data Engineer", "Data Analyst"]
ROLE_PAIRS = [
    ("Data Scientist", "Data Engineer"),
    ("Data Scientist", "Data Analyst"),
    ("Data Engineer", "Data Analyst"),
]


def summarize_roles(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for role in ROLE_ORDER:
        part = df[df["role"] == role]
        if len(part) == 0:
            continue
        rows.append({
            "role": role,
            "n_posts": len(part),
            "n_companies": part["company"].nunique(),
            "mean_pct": part["soft_ratio"].mean() * 100,
            "median_pct": part["soft_ratio"].median() * 100,
            "at_least_one_pct": (part["soft_count"] > 0).mean() * 100,
        })
    return pd.DataFrame(rows)


def bootstrap_by_company(
    df: pd.DataFrame,
    n_boot: int = 2000,
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Estimate post-weighted means using shared company-cluster resamples.

    Confidence intervals are percentile intervals. Pairwise p-values use the
    centered bootstrap approximation and can be adjusted with holm_adjust.
    """
    if df.empty or n_boot < 1:
        raise ValueError("Provide nonempty data and a positive n_boot.")
    if not df["soft_ratio"].between(0, 1).all():
        raise ValueError("soft_ratio must be finite and between zero and one.")
    data = df.copy()
    missing_company = data["company"].isna() | data["company"].astype(str).str.strip().eq("")
    n_missing_company = int(missing_company.sum())
    cluster_codes, companies = pd.factorize(data["company"].where(~missing_company))
    cluster_codes[missing_company.to_numpy()] = np.arange(
        len(companies), len(companies) + n_missing_company
    )
    data["_cluster"] = cluster_codes
    sums = data.pivot_table(index="_cluster", columns="role",
                            values="soft_ratio", aggfunc="sum", fill_value=0).reindex(
                                columns=ROLE_ORDER, fill_value=0).to_numpy()
    counts = pd.crosstab(data["_cluster"], data["role"]).reindex(
        index=sorted(data["_cluster"].unique()), columns=ROLE_ORDER, fill_value=0
    ).to_numpy()

    observed = summarize_roles(data)
    role_means = observed.set_index("role")["mean_pct"].to_dict()

    rng = np.random.default_rng(seed)
    boot_means = {role: [] for role in ROLE_ORDER}
    boot_diffs = {pair: [] for pair in ROLE_PAIRS}
    valid_count = 0

    for _ in range(n_boot):
        chosen = rng.integers(0, len(sums), size=len(sums))
        sampled_sums = sums[chosen].sum(axis=0)
        sampled_counts = counts[chosen].sum(axis=0)
        boot_role_means = {}
        for index, role in enumerate(ROLE_ORDER):
            if sampled_counts[index]:
                boot_role_means[role] = sampled_sums[index] / sampled_counts[index] * 100
        if all(role in boot_role_means for role in ROLE_ORDER):
            valid_count += 1
        for role, value in boot_role_means.items():
            boot_means[role].append(value)
        for left, right in ROLE_PAIRS:
            if left in boot_role_means and right in boot_role_means:
                boot_diffs[(left, right)].append(
                    boot_role_means[left] - boot_role_means[right]
                )

    role_rows = []
    for row in observed.itertuples(index=False):
        values = np.asarray(boot_means[row.role])
        ci_low, ci_high = np.percentile(values, [2.5, 97.5]) if len(values) else (np.nan, np.nan)
        role_rows.append({
            "role": row.role,
            "n_posts": row.n_posts,
            "n_companies": row.n_companies,
            "mean_pct": row.mean_pct,
            "median_pct": row.median_pct,
            "at_least_one_pct": row.at_least_one_pct,
            "ci_low_pct": ci_low,
            "ci_high_pct": ci_high,
        })
    role_ci = pd.DataFrame(role_rows)

    diff_rows = []
    for left, right in ROLE_PAIRS:
        observed_diff = role_means.get(left, np.nan) - role_means.get(right, np.nan)
        values = np.asarray(boot_diffs[(left, right)])
        ci_low, ci_high = np.percentile(values, [2.5, 97.5]) if len(values) else (np.nan, np.nan)
        if len(values):
            p = (1 + np.sum(np.abs(values - observed_diff) >= abs(observed_diff))) / (1 + len(values))
        else:
            p = np.nan
        diff_rows.append({
            "pair": f"{left} - {right}",
            "left": left,
            "right": right,
            "difference_pp": observed_diff,
            "ci_low_pp": ci_low,
            "ci_high_pp": ci_high,
            "p_raw": p,
            "n_valid_boot": len(values),
        })
    diffs = pd.DataFrame(diff_rows)
    return role_ci, diffs, pd.DataFrame({
        "n_missing_company": [n_missing_company],
        "n_clusters": [len(sums)],
        "n_boot": [n_boot],
        "n_valid_all_roles": [valid_count],
    })


def holm_adjust(diffs: pd.DataFrame) -> pd.DataFrame:
    result = diffs.copy()
    valid = result["p_raw"].notna()
    indexed = np.flatnonzero(valid.to_numpy())
    ordered = indexed[np.argsort(result.loc[valid, "p_raw"].to_numpy())]
    adjusted = np.full(len(result), np.nan)
    running = 0.0
    m = len(ordered)
    for rank, idx in enumerate(ordered):
        running = max(running, (m - rank) * float(result.iloc[idx]["p_raw"]))
        adjusted[idx] = min(running, 1.0)
    result["p_holm"] = adjusted
    result["significant_0_05"] = result["p_holm"] < 0.05
    return result


def three_differences(df: pd.DataFrame) -> dict:
    means = df.groupby("role")["soft_ratio"].mean() * 100
    return {
        f"{left} - {right}": means[left] - means[right]
        for left, right in ROLE_PAIRS
        if left in means.index and right in means.index
    }


def stratified_table(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    rows = []
    for group, group_df in df.groupby(group_col, dropna=False):
        for role in ROLE_ORDER:
            part = group_df[group_df["role"] == role]
            if len(part):
                rows.append({
                    group_col: group,
                    "role": role,
                    "n_posts": len(part),
                    "n_companies": part["company"].nunique(),
                    "mean_pct": part["soft_ratio"].mean() * 100,
                })
    return pd.DataFrame(rows)
