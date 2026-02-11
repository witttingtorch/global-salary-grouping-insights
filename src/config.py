from pathlib import Path

# ============================================================
# Project Paths
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_TABLES_DIR = OUTPUT_DIR / "tables"
OUTPUT_FIGURES_DIR = OUTPUT_DIR / "figures"
OUTPUT_REPORTS_DIR = OUTPUT_DIR / "reports"

DASHBOARD_DIR = BASE_DIR / "dashboards"


# ============================================================
# Core Column Names (No Magic Strings)
# ============================================================

COUNTRY_COL = "country"

SALARY_COL = "median_salary_usd"
COST_OF_LIVING_COL = "cost_of_living_index"
INCOME_COL = "income_per_capita"

ADJUSTED_SALARY_COL = "adjusted_salary_index"
SALARY_MULTIPLIER_COL = "salary_multiplier"
SALARY_TIER_COL = "salary_tier"
CLUSTER_COL = "cluster"


# ============================================================
# Feature Engineering
# ============================================================

RAW_FEATURES = [
    SALARY_COL,
    COST_OF_LIVING_COL,
    INCOME_COL,
]

NORMALIZED_SUFFIX = "_z"


# ============================================================
# Clustering Configuration
# ============================================================

N_CLUSTERS = 4
RANDOM_STATE = 42

CLUSTER_FEATURES = [
    f"{SALARY_COL}{NORMALIZED_SUFFIX}",
    f"{COST_OF_LIVING_COL}{NORMALIZED_SUFFIX}",
    f"{INCOME_COL}{NORMALIZED_SUFFIX}",
    f"{ADJUSTED_SALARY_COL}{NORMALIZED_SUFFIX}",
]


# ============================================================
# Business Defaults
# ============================================================

REFERENCE_COUNTRY = "United States"

SALARY_TIER_LABELS = {
    1: "Tier 1 – Top Global Markets",
    2: "Tier 2 – Strong Markets",
    3: "Tier 3 – Emerging Competitive",
    4: "Tier 4 – Cost-Optimized",
}


# ============================================================
# Output File Names
# ============================================================

COUNTRY_SALARY_BANDS_FILE = OUTPUT_TABLES_DIR / "country_salary_bands.csv"
COUNTRY_MULTIPLIERS_FILE = OUTPUT_TABLES_DIR / "country_salary_multipliers.csv"
