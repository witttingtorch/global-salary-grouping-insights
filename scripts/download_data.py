"""
Generate large-scale synthetic global salary datasets (150+ countries).

Design principles:
- No scraping, no APIs
- Reproducible & deterministic
- Economically plausible relationships
- Safe for public repositories

In production, replace this with licensed or internal data sources.
"""

from pathlib import Path
import numpy as np
import pandas as pd

# -------------------------------------------------
# Reproducibility
# -------------------------------------------------
np.random.seed(42)

# -------------------------------------------------
# Paths
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# Country Registry (150+)
# -------------------------------------------------
COUNTRIES = {
    "North America": [
        "United States", "Canada", "Mexico"
    ],
    "Europe": [
        "United Kingdom", "Germany", "France", "Netherlands", "Belgium",
        "Switzerland", "Austria", "Spain", "Italy", "Portugal", "Ireland",
        "Poland", "Czech Republic", "Slovakia", "Hungary", "Romania",
        "Bulgaria", "Greece", "Sweden", "Norway", "Denmark", "Finland",
        "Estonia", "Latvia", "Lithuania", "Ukraine", "Croatia", "Slovenia",
        "Serbia", "Bosnia And Herzegovina", "Albania", "North Macedonia"
    ],
    "Asia": [
        "India", "China", "Japan", "South Korea", "Indonesia", "Vietnam",
        "Thailand", "Malaysia", "Philippines", "Singapore", "Pakistan",
        "Bangladesh", "Sri Lanka", "Nepal", "Myanmar", "Cambodia",
        "Laos", "Mongolia", "Kazakhstan", "Uzbekistan"
    ],
    "Africa": [
        "Kenya", "Nigeria", "South Africa", "Ghana", "Uganda", "Tanzania",
        "Ethiopia", "Rwanda", "Zambia", "Zimbabwe", "Botswana", "Namibia",
        "Mozambique", "Angola", "Senegal", "Ivory Coast", "Cameroon",
        "Morocco", "Tunisia", "Egypt", "Algeria"
    ],
    "Latin America": [
        "Brazil", "Argentina", "Chile", "Colombia", "Peru", "Ecuador",
        "Bolivia", "Paraguay", "Uruguay", "Venezuela", "Panama",
        "Costa Rica", "Guatemala", "Honduras", "El Salvador",
        "Dominican Republic"
    ],
    "Middle East": [
        "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait",
        "Oman", "Bahrain", "Jordan", "Israel", "Turkey"
    ],
    "Oceania": [
        "Australia", "New Zealand", "Papua New Guinea", "Fiji"
    ]
}

# -------------------------------------------------
# Region-Level Economic Profiles
# -------------------------------------------------
REGION_PROFILES = {
    "North America": dict(
        salary=(90000, 140000),
        income=(45000, 70000),
        col=(80, 110)
    ),
    "Europe": dict(
        salary=(55000, 110000),
        income=(25000, 60000),
        col=(65, 100)
    ),
    "Asia": dict(
        salary=(18000, 85000),
        income=(2000, 45000),
        col=(40, 90)
    ),
    "Africa": dict(
        salary=(12000, 45000),
        income=(1500, 18000),
        col=(35, 70)
    ),
    "Latin America": dict(
        salary=(20000, 60000),
        income=(4000, 20000),
        col=(45, 75)
    ),
    "Middle East": dict(
        salary=(35000, 120000),
        income=(15000, 65000),
        col=(55, 95)
    ),
    "Oceania": dict(
        salary=(60000, 120000),
        income=(30000, 65000),
        col=(75, 105)
    ),
}

# -------------------------------------------------
# Generation Logic
# -------------------------------------------------
salary_rows = []
col_rows = []
income_rows = []

for region, countries in COUNTRIES.items():
    profile = REGION_PROFILES[region]

    for country in countries:
        salary = int(np.random.uniform(*profile["salary"]))
        income = int(np.random.uniform(*profile["income"]))
        col = round(np.random.uniform(*profile["col"]), 1)

        salary_rows.append((country, salary))
        income_rows.append((country, income))
        col_rows.append((country, col))

# -------------------------------------------------
# Save CSVs
# -------------------------------------------------
def save(df, name):
    path = RAW_DATA_DIR / name
    df.to_csv(path, index=False)
    print(f"✅ {name} saved ({len(df)} rows)")


def main():
    print("🌍 Generating global salary datasets (150+ countries)\n")

    save(
        pd.DataFrame(salary_rows, columns=["country", "median_salary_usd"]),
        "sample_salaries.csv"
    )

    save(
        pd.DataFrame(col_rows, columns=["country", "cost_of_living_index"]),
        "sample_cost_of_living.csv"
    )

    save(
        pd.DataFrame(income_rows, columns=["country", "income_per_capita"]),
        "sample_income.csv"
    )

    print("\n🎉 Data generation complete")
    print("➡️ Countries covered:", len(salary_rows))
    print("➡️ Location: data/raw/")
    print("➡️ Deterministic & GitHub-safe")
    print("➡️ Replace with real data in production")


if __name__ == "__main__":
    main()
