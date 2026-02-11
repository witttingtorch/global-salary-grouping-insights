"""
Global Salary Grouping Insights

A modular analytics package for building data-driven
global compensation bands using salary, cost-of-living,
and economic indicators.

This package is designed to be:
- Reproducible
- Interpretable
- Business-oriented
"""

__version__ = "0.1.0"

from .config import (
    DATA_RAW,
    DATA_PROCESSED,
    OUTPUT_TABLES,
    CLUSTER_FEATURES,
    N_CLUSTERS,
    RANDOM_STATE,
)

from .preprocess import (
    standardize_country_names,
    merge_datasets,
)

from .normalization import (
    normalize_features,
)

from .salary_index import (
    compute_adjusted_salary_index,
    compute_salary_multiplier,
)

from .clustering import (
    cluster_countries,
    assign_salary_tiers,
)

from .evaluation import (
    tier_summary,
)

__all__ = [
    "DATA_RAW",
    "DATA_PROCESSED",
    "OUTPUT_TABLES",
    "CLUSTER_FEATURES",
    "N_CLUSTERS",
    "RANDOM_STATE",
    "standardize_country_names",
    "merge_datasets",
    "normalize_features",
    "compute_adjusted_salary_index",
    "compute_salary_multiplier",
    "cluster_countries",
    "assign_salary_tiers",
    "tier_summary",
]
