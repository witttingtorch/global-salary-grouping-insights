import pandas as pd


def compute_adjusted_salary_index(
    df: pd.DataFrame,
    salary_col: str = "median_salary_usd",
    col_index_col: str = "cost_of_living_index",
    output_col: str = "adjusted_salary_index"
) -> pd.DataFrame:
    """
    Compute purchasing-power-adjusted salary index.

    Formula:
        Adjusted Salary Index = Salary / Cost of Living Index

    Interpretation:
    - Higher value = stronger real purchasing power
    - Enables fair cross-country comparison

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    salary_col : str
        Nominal salary column (USD).
    col_index_col : str
        Cost of living index column.
    output_col : str
        Name of output index column.

    Returns
    -------
    pd.DataFrame
        DataFrame with adjusted salary index.
    """

    required_cols = {salary_col, col_index_col}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            f"Missing required columns: {required_cols - set(df.columns)}"
        )

    if (df[col_index_col] <= 0).any():
        raise ValueError("Cost of living index must be positive")

    df = df.copy()
    df[output_col] = df[salary_col] / df[col_index_col]

    return df


def compute_composite_salary_score(
    df: pd.DataFrame,
    weights: dict,
    output_col: str = "composite_salary_score"
) -> pd.DataFrame:
    """
    Compute a weighted composite salary score.

    This score allows blending multiple economic signals
    into a single ranking metric.

    Example weights:
        {
            "adjusted_salary_index": 0.5,
            "median_salary_usd": 0.3,
            "income_per_capita": 0.2
        }

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    weights : dict
        Column → weight mapping (must sum to 1).
    output_col : str
        Name of output score column.

    Returns
    -------
    pd.DataFrame
        DataFrame with composite salary score.
    """

    if not weights:
        raise ValueError("Weights dictionary must not be empty")

    missing_cols = set(weights.keys()) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing columns for composite score: {missing_cols}")

    weight_sum = sum(weights.values())
    if round(weight_sum, 4) != 1.0:
        raise ValueError("Weights must sum to 1.0")

    df = df.copy()
    df[output_col] = 0.0

    for col, weight in weights.items():
        df[output_col] += df[col] * weight

    return df


def compute_salary_multiplier(
    df: pd.DataFrame,
    reference_country: str = "United States",
    country_col: str = "country",
    index_col: str = "adjusted_salary_index",
    output_col: str = "salary_multiplier"
) -> pd.DataFrame:
    """
    Compute salary multipliers relative to a reference market.

    Interpretation:
    - 1.00 = same purchasing power as reference country
    - 0.70 = 70% of reference purchasing power
    - Enables consistent global offers

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    reference_country : str
        Country used as baseline.
    country_col : str
        Country column name.
    index_col : str
        Purchasing power index column.
    output_col : str
        Name of output multiplier column.

    Returns
    -------
    pd.DataFrame
        DataFrame with salary multipliers.
    """

    required_cols = {country_col, index_col}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            f"Missing required columns: {required_cols - set(df.columns)}"
        )

    ref_row = df[df[country_col] == reference_country]
    if ref_row.empty:
        raise ValueError(f"Reference country not found: {reference_country}")

    ref_value = ref_row[index_col].iloc[0]

    df = df.copy()
    df[output_col] = (df[index_col] / ref_value).round(2)

    return df


def rank_countries(
    df: pd.DataFrame,
    score_col: str = "adjusted_salary_index",
    ascending: bool = False
) -> pd.DataFrame:
    """
    Rank countries by salary strength.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    score_col : str
        Column used for ranking.
    ascending : bool
        Sort direction.

    Returns
    -------
    pd.DataFrame
        Ranked dataframe.
    """

    if score_col not in df.columns:
        raise ValueError(f"Missing column: {score_col}")

    df = df.copy()
    df["rank"] = df[score_col].rank(
        method="dense",
        ascending=ascending
    ).astype(int)

    return df.sort_values("rank")
