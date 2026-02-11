import pandas as pd
import pytest

from src.clustering import (
    cluster_countries,
    assign_salary_tiers,
    summarize_clusters,
)


@pytest.fixture
def sample_df():
    """
    Minimal but realistic dataset for clustering tests.
    """
    return pd.DataFrame({
        "country": [
            "United States",
            "Germany",
            "Kenya",
            "India"
        ],
        "adjusted_salary_index": [1.0, 0.85, 0.35, 0.40],
        "median_salary_usd": [120000, 90000, 20000, 25000],
        "cost_of_living_index": [100, 85, 45, 50],
        "income_per_capita": [65000, 52000, 2100, 2300],
        # normalized features (mocked)
        "adjusted_salary_index_z": [1.2, 0.6, -0.9, -0.7],
        "median_salary_usd_z": [1.3, 0.7, -1.0, -0.8],
        "cost_of_living_index_z": [1.1, 0.5, -0.8, -0.7],
        "income_per_capita_z": [1.4, 0.8, -1.1, -1.0],
    })


def test_cluster_countries_adds_cluster_column(sample_df):
    df = cluster_countries(
        sample_df,
        feature_cols=[
            "adjusted_salary_index_z",
            "median_salary_usd_z",
            "cost_of_living_index_z",
            "income_per_capita_z",
        ],
        n_clusters=2,
        random_state=42,
    )

    assert "cluster" in df.columns
    assert df["cluster"].nunique() == 2


def test_cluster_countries_missing_features_raises_error(sample_df):
    with pytest.raises(ValueError):
        cluster_countries(
            sample_df,
            feature_cols=["non_existent_feature"],
            n_clusters=2,
        )


def test_assign_salary_tiers_creates_tiers(sample_df):
    df = sample_df.copy()
    df["cluster"] = [0, 0, 1, 1]

    df = assign_salary_tiers(df)

    assert "salary_tier" in df.columns
    assert set(df["salary_tier"]) == {"Tier 1", "Tier 2"}


def test_assign_salary_tiers_orders_by_purchasing_power(sample_df):
    df = sample_df.copy()
    df["cluster"] = [0, 0, 1, 1]

    df = assign_salary_tiers(df)

    tier_means = (
        df.groupby("salary_tier")["adjusted_salary_index"]
        .mean()
        .values
    )

    assert tier_means[0] >= tier_means[1]


def test_assign_salary_tiers_requires_cluster_column(sample_df):
    with pytest.raises(ValueError):
        assign_salary_tiers(sample_df)


def test_summarize_clusters_returns_expected_columns(sample_df):
    df = sample_df.copy()
    df["cluster"] = [0, 0, 1, 1]
    df = assign_salary_tiers(df)

    summary = summarize_clusters(df)

    expected_cols = {
        "salary_tier",
        "countries",
        "median_adjusted_salary",
        "mean_adjusted_salary",
    }

    assert expected_cols.issubset(summary.columns)


def test_summarize_clusters_counts_countries_correctly(sample_df):
    df = sample_df.copy()
    df["cluster"] = [0, 0, 1, 1]
    df = assign_salary_tiers(df)

    summary = summarize_clusters(df)

    assert summary["countries"].sum() == len(sample_df)
