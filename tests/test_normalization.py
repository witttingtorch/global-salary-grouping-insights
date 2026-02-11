import pandas as pd
import pytest

from src.normalization import (
    normalize_features,
    min_max_scale,
)


@pytest.fixture
def sample_df():
    """
    Simple numeric dataset for normalization tests.
    """
    return pd.DataFrame({
        "median_salary_usd": [100000, 80000, 30000, 25000],
        "cost_of_living_index": [100, 85, 50, 45],
        "income_per_capita": [60000, 52000, 2100, 2300],
    })


def test_normalize_features_creates_z_score_columns(sample_df):
    df = normalize_features(
        sample_df,
        feature_cols=[
            "median_salary_usd",
            "cost_of_living_index",
            "income_per_capita",
        ]
    )

    for col in [
        "median_salary_usd_z",
        "cost_of_living_index_z",
        "income_per_capita_z",
    ]:
        assert col in df.columns


def test_normalize_features_preserves_row_count(sample_df):
    df = normalize_features(
        sample_df,
        feature_cols=[
            "median_salary_usd",
            "cost_of_living_index",
            "income_per_capita",
        ]
    )

    assert len(df) == len(sample_df)


def test_normalize_features_zero_mean(sample_df):
    df = normalize_features(
        sample_df,
        feature_cols=["median_salary_usd"]
    )

    mean = df["median_salary_usd_z"].mean()
    assert abs(mean) < 1e-8


def test_normalize_features_unit_variance(sample_df):
    df = normalize_features(
        sample_df,
        feature_cols=["median_salary_usd"]
    )

    std = df["median_salary_usd_z"].std(ddof=0)
    assert abs(std - 1.0) < 1e-8


def test_normalize_features_missing_column_raises_error(sample_df):
    with pytest.raises(ValueError):
        normalize_features(
            sample_df,
            feature_cols=["non_existent_column"]
        )


def test_min_max_scale_creates_scaled_columns(sample_df):
    df = min_max_scale(
        sample_df,
        feature_cols=["median_salary_usd"]
    )

    assert "median_salary_usd_mm" in df.columns


def test_min_max_scale_bounds(sample_df):
    df = min_max_scale(
        sample_df,
        feature_cols=["median_salary_usd"]
    )

    assert df["median_salary_usd_mm"].min() == 0.0
    assert df["median_salary_usd_mm"].max() == 1.0


def test_min_max_scale_constant_column(sample_df):
    df = sample_df.copy()
    df["constant_feature"] = 1

    df = min_max_scale(
        df,
        feature_cols=["constant_feature"]
    )

    assert df["constant_feature_mm"].eq(0.0).all()


def test_min_max_scale_missing_column_raises_error(sample_df):
    with pytest.raises(ValueError):
        min_max_scale(
            sample_df,
            feature_cols=["missing_column"]
        )
