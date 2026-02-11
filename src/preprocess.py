import pandas as pd


def standardize_country_names(
    df: pd.DataFrame,
    country_col: str = "country"
) -> pd.DataFrame:
    """
    Standardize country names to improve merge reliability.

    Operations:
    - Trim whitespace
    - Title case formatting
    - Common alias normalization

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    country_col : str
        Column containing country names.

    Returns
    -------
    pd.DataFrame
        DataFrame with standardized country names.
    """

    if country_col not in df.columns:
        raise ValueError(f"Missing column: {country_col}")

    df = df.copy()

    df[country_col] = (
        df[country_col]
        .astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

    # Common country name harmonization
    country_aliases = {
        "United States Of America": "United States",
        "Usa": "United States",
        "Uk": "United Kingdom",
        "South Korea": "Korea, Republic Of",
        "Russia": "Russian Federation",
    }

    df[country_col] = df[country_col].replace(country_aliases)

    return df


def validate_numeric_columns(
    df: pd.DataFrame,
    numeric_cols: list
) -> None:
    """
    Validate that specified columns are numeric and non-null.

    Raises ValueError if validation fails.
    """

    missing_cols = set(numeric_cols) - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    for col in numeric_cols:
        if not pd.api.types.is_numeric_dtype(df[col]):
            raise ValueError(f"Column '{col}' must be numeric")

        if df[col].isna().any():
            raise ValueError(f"Column '{col}' contains missing values")


def merge_datasets(
    salaries_df: pd.DataFrame,
    col_df: pd.DataFrame,
    income_df: pd.DataFrame,
    country_col: str = "country"
) -> pd.DataFrame:
    """
    Merge salary, cost-of-living, and income datasets.

    Uses inner joins to ensure all metrics are present,
    preventing distorted salary indices.

    Returns
    -------
    pd.DataFrame
        Merged dataset.
    """

    for df in [salaries_df, col_df, income_df]:
        standardize_country_names(df, country_col)

    merged = (
        salaries_df
        .merge(col_df, on=country_col, how="inner")
        .merge(income_df, on=country_col, how="inner")
    )

    return merged


def drop_outliers_iqr(
    df: pd.DataFrame,
    col: str
) -> pd.DataFrame:
    """
    Remove extreme outliers using the IQR method.

    Useful for stabilizing clustering when salary data
    contains reporting errors or anomalies.

    Returns
    -------
    pd.DataFrame
        DataFrame with outliers removed.
    """

    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return df[(df[col] >= lower) & (df[col] <= upper)]
