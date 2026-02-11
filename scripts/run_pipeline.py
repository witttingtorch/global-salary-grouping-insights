"""
End-to-end pipeline for Global Salary Grouping Insights.

Steps:
1. Load raw data
2. Preprocess & validate
3. Compute salary indices
4. Normalize features
5. Cluster countries into salary tiers
6. Compute salary multipliers
7. Save outputs for dashboard & reporting

Run:
    python run_pipeline.py
"""

from pathlib import Path
import pandas as pd

# -------------------------------
# Import project modules
# -------------------------------
from src.config import (
    RAW_DATA_DIR,
    OUTPUT_TABLES_DIR,
    COUNTRY_SALARY_BANDS_FILE,
    COUNTRY_MULTIPLIERS_FILE,
    SALARY_COL,
    COST_OF_LIVING_COL,
    INCOME_COL,
    CLUSTER_FEATURES,
    N_CLUSTERS,
    RANDOM_STATE,
    REFERENCE_COUNTRY,
)

from src.preprocess import (
    merge_datasets,
    validate_numeric_columns,
)

from src.salary_index import (
    compute_adjusted_salary_index,
    compute_salary_multiplier,
)

from src.normalization import normalize_features
from src.clustering import cluster_countries, assign_salary_tiers
from src.evaluation import tier_summary


# -------------------------------
# Helpers
# -------------------------------
def load_csv(filename: str) -> pd.DataFrame:
    path = RAW_DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Missing required file: {path}\n"
            f"Run: python scripts/download_data.py"
        )
    return pd.read_csv(path)


# -------------------------------
# Main Pipeline
# -------------------------------
def main():
    print("🚀 Running Global Salary Grouping Pipeline\n")

    # Ensure output directory exists
    OUTPUT_TABLES_DIR.mkdir(parents=True, exist_ok=True)

    # ---------------------------
    # 1. Load raw data
    # ---------------------------
    print("📥 Loading raw datasets...")
    salaries = load_csv("sample_salaries.csv")
    col_index = load_csv("sample_cost_of_living.csv")
    income = load_csv("sample_income.csv")

    # ---------------------------
    # 2. Preprocess & merge
    # ---------------------------
    print("🧹 Preprocessing & merging datasets...")
    df = merge_datasets(salaries, col_index, income)

    validate_numeric_columns(
        df,
        [SALARY_COL, COST_OF_LIVING_COL, INCOME_COL],
    )

    # ---------------------------
    # 3. Salary index
    # ---------------------------
    print("💰 Computing adjusted salary index...")
    df = compute_adjusted_salary_index(df)

    # ---------------------------
    # 4. Normalize features
    # ---------------------------
    print("📐 Normalizing features...")
    df = normalize_features(
        df,
        feature_cols=[
            SALARY_COL,
            COST_OF_LIVING_COL,
            INCOME_COL,
            "adjusted_salary_index",
        ],
    )

    # ---------------------------
    # 5. Clustering
    # ---------------------------
    print("🧠 Clustering countries into salary tiers...")
    df = cluster_countries(
        df,
        feature_cols=CLUSTER_FEATURES,
        n_clusters=N_CLUSTERS,
        random_state=RANDOM_STATE,
    )

    df = assign_salary_tiers(df)

    # ---------------------------
    # 6. Salary multipliers
    # ---------------------------
    print("🌍 Computing salary multipliers...")
    df = compute_salary_multiplier(
        df,
        reference_country=REFERENCE_COUNTRY,
    )

    # ---------------------------
    # 7. Save outputs
    # ---------------------------
    print("💾 Saving outputs...")

    salary_bands = df[
        [
            "country",
            "salary_tier",
            SALARY_COL,
            COST_OF_LIVING_COL,
            "adjusted_salary_index",
        ]
    ].sort_values(
        ["salary_tier", "adjusted_salary_index"],
        ascending=[True, False],
    )

    salary_multipliers = df[
        [
            "country",
            "salary_tier",
            SALARY_COL,
            "salary_multiplier",
        ]
    ].sort_values("salary_multiplier", ascending=False)

    salary_bands.to_csv(COUNTRY_SALARY_BANDS_FILE, index=False)
    salary_multipliers.to_csv(COUNTRY_MULTIPLIERS_FILE, index=False)

    # ---------------------------
    # 8. Executive summary
    # ---------------------------
    print("\n📊 Salary Tier Summary")
    print(tier_summary(df).to_string(index=False))

    print("\n✅ Pipeline complete")
    print(f"➡️ Salary bands: {COUNTRY_SALARY_BANDS_FILE}")
    print(f"➡️ Salary multipliers: {COUNTRY_MULTIPLIERS_FILE}")
    print("\n➡️ You can now run:")
    print("   streamlit run dashboards/app.py")


# -------------------------------
# Entrypoint
# -------------------------------
if __name__ == "__main__":
    main()
