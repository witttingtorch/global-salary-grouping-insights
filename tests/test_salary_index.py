import pandas as pd
import pytest

from src.salary_index import (
    compute_adjusted_salary_index,
    compute_composite_salary_score,
    compute_salary_multiplier,
    rank_countries,
)


@pytest.fixture
def sample_df():
    """
    Minimal but realistic salary dataset.
    """
    return pd.DataFrame({
        "country": [
            "United States",
            "Germany",
            "Kenya",
            "India"
        ],
        "median_salary_usd": [120000, 90000, 20000, 25000],
        "cost_of_living_index": [100, 85, 45, 50],
        "income_per_capita": [65000, 52000, 2100, 2300],
    })


# -------------------------------------------------
# Adjusted Salary Index
# -------------------------------------------------

def test_compute_adjusted_salary_index_creates_column(sample_df):
    df = compute_adjusted_salary_index(sample_df)

    assert "adjusted_salary_index" in df.columns


def test_compute_adjusted_salary_index_correct_values(sample_df):
    df = compute_adjusted_salary_index(sample_df)

    expected = sample_df["median_salary_usd"] / sample_df["cost_of_living_index"]
    pd.testing.assert_series_equal(
        df["adjusted_salary_index"],
        expected,
        check_names=False
    )


def test_compute_adjusted_salary_index_invalid_col_index_raises_error(sample_df):
    df = sample_df.copy()
    df.loc[0, "cost_of_living_index"] = 0

    with pytest.raises(ValueError):
        compute_adjusted_salary_index(df)


# -------------------------------------------------
# Composite Salary Score
# -------------------------------------------------

def test_compute_composite_salary_score(sample_df):
    df = compute_adjusted_salary_index(sample_df)

    weights = {
        "adjusted_salary_index": 0.5,
        "median_salary_usd": 0.3,
        "income_per_capita": 0.2,
    }

    df = compute_composite_salary_score(df, weights)

    assert "composite_salary_score" in df.columns


def test_compute_composite_salary_score_weights_sum_check(sample_df):
    df = compute_adjusted_salary_index(sample_df)

    weights = {
        "adjusted_salary_index": 0.6,
        "median_salary_usd": 0.3,
    }

    with pytest.raises(ValueError):
        compute_composite_salary_score(df, weights)


# -------------------------------------------------
# Salary Multiplier
# -------------------------------------------------

def test_compute_salary_multiplier_creates_column(sample_df):
    df = compute_adjusted_salary_index(sample_df)
    df = compute_salary_multiplier(df, reference_country="United States")

    assert "salary_multiplier" in df.columns


def test_compute_salary_multiplier_reference_equals_one(sample_df):
    df = compute_adjusted_salary_index(sample_df)
    df = compute_salary_multiplier(df, reference_country="United States")

    ref = df[df["country"] == "United States"]["salary_multiplier"].iloc[0]
    assert ref == 1.0


def test_compute_salary_multiplier_missing_reference_raises_error(sample_df):
    df = compute_adjusted_salary_index(sample_df)

    with pytest.raises(ValueError):
        compute_salary_multiplier(df, reference_country="Nonexistent Country")


# -------------------------------------------------
# Ranking
# -------------------------------------------------

def test_rank_countries_creates_rank_column(sample_df):
    df = compute_adjusted_salary_index(sample_df)
    df = rank_countries(df)

    assert "rank" in df.columns


def test_rank_countries_orders_correctly(sample_df):
    df = compute_adjusted_salary_index(sample_df)
    df = rank_countries(df)

    top_country = df.iloc[0]["country"]
    assert top_country == "United States"
