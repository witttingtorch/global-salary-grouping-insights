import pandas as pd


def tier_summary(
    df: pd.DataFrame,
    tier_col: str = "salary_tier",
    country_col: str = "country",
    salary_col: str = "median_salary_usd",
    index_col: str = "adjusted_salary_index"
) -> pd.DataFrame:
    """
    Executive-level summary of salary tiers.

    Provides high-level statistics used to validate that
    salary bands are economically sensible and internally consistent.

    Returns
    -------
    pd.DataFrame
        Tier-level summary table.
    """

    required_cols = {tier_col, country_col, salary_col, index_col}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            f"Missing required columns: {required_cols - set(df.columns)}"
        )

    summary = (
        df.groupby(tier_col)
        .agg(
            countries=(country_col, "count"),
            median_salary_usd=(salary_col, "median"),
            mean_salary_usd=(salary_col, "mean"),
            median_adjusted_salary_index=(index_col, "median"),
            mean_adjusted_salary_index=(index_col, "mean"),
        )
        .reset_index()
        .sort_values("median_adjusted_salary_index", ascending=False)
    )

    return summary


def tier_dispersion(
    df: pd.DataFrame,
    tier_col: str = "salary_tier",
    index_col: str = "adjusted_salary_index"
) -> pd.DataFrame:
    """
    Measure internal consistency within each salary tier.

    High dispersion may indicate:
    - Too many countries in a tier
    - Mis-clustering
    - Need for additional features

    Returns
    -------
    pd.DataFrame
        Dispersion metrics per tier.
    """

    required_cols = {tier_col, index_col}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            f"Missing required columns: {required_cols - set(df.columns)}"
        )

    dispersion = (
        df.groupby(tier_col)[index_col]
        .agg(
            std_dev="std",
            min_value="min",
            max_value="max",
        )
        .reset_index()
    )

    dispersion["range"] = (
        dispersion["max_value"] - dispersion["min_value"]
    )

    return dispersion


def flag_outliers(
    df: pd.DataFrame,
    tier_col: str = "salary_tier",
    index_col: str = "adjusted_salary_index",
    z_threshold: float = 2.0
) -> pd.DataFrame:
    """
    Identify countries that may not belong in their assigned tier.

    Uses z-score within each tier to flag unusual purchasing power.

    Returns
    -------
    pd.DataFrame
        Rows flagged as potential outliers.
    """

    required_cols = {tier_col, index_col}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            f"Missing required columns: {required_cols - set(df.columns)}"
        )

    df = df.copy()

    df["tier_mean"] = (
        df.groupby(tier_col)[index_col].transform("mean")
    )
    df["tier_std"] = (
        df.groupby(tier_col)[index_col].transform("std")
    )

    df["z_score"] = (
        (df[index_col] - df["tier_mean"]) / df["tier_std"]
    )

    outliers = df[df["z_score"].abs() > z_threshold]

    return outliers[
        ["country", tier_col, index_col, "z_score"]
    ].sort_values("z_score", ascending=False)


def validate_tier_ordering(
    df: pd.DataFrame,
    tier_col: str = "salary_tier",
    index_col: str = "adjusted_salary_index"
) -> bool:
    """
    Validate that tiers are monotonically ordered by purchasing power.

    Returns
    -------
    bool
        True if ordering is valid, False otherwise.
    """

    tier_means = (
        df.groupby(tier_col)[index_col]
        .mean()
        .values
    )

    return all(
        earlier >= later
        for earlier, later in zip(tier_means, tier_means[1:])
    )
