import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Global Salary Grouping Insights",
    page_icon="🌍",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("🌍 Global Salary Grouping Insights")
st.markdown(
    """
    **A data-driven framework for equitable global compensation.**  
    This dashboard groups countries into salary bands using real salary,
    cost-of-living, and economic indicators.
    """
)

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    bands = pd.read_csv("outputs/tables/country_salary_bands.csv")
    multipliers = pd.read_csv("outputs/tables/country_salary_multipliers.csv")
    return bands, multipliers


bands_df, multipliers_df = load_data()

# -----------------------------
# Sidebar Controls
# -----------------------------
st.sidebar.header("Controls")

tier_filter = st.sidebar.multiselect(
    "Select Salary Tiers",
    options=sorted(bands_df["salary_tier"].unique()),
    default=sorted(bands_df["salary_tier"].unique())
)

selected_country = st.sidebar.selectbox(
    "Country Pay Benchmark",
    options=sorted(multipliers_df["country"].unique())
)

# -----------------------------
# Filtered Data
# -----------------------------
filtered_df = bands_df[bands_df["salary_tier"].isin(tier_filter)]

# -----------------------------
# KPI Section
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "Countries Covered",
    filtered_df["country"].nunique()
)

col2.metric(
    "Salary Tiers",
    filtered_df["salary_tier"].nunique()
)

col3.metric(
    "Median Adjusted Salary Index",
    round(filtered_df["adjusted_salary_index"].median(), 2)
)

st.divider()

# -----------------------------
# Global Salary Scatter
# -----------------------------
st.subheader("💰 Cost of Living vs Purchasing Power")

fig_scatter = px.scatter(
    filtered_df,
    x="cost_of_living_index",
    y="adjusted_salary_index",
    color="salary_tier",
    size="median_salary_usd",
    hover_name="country",
    labels={
        "cost_of_living_index": "Cost of Living Index",
        "adjusted_salary_index": "Adjusted Salary Index"
    }
)

st.plotly_chart(fig_scatter, use_container_width=True)

# -----------------------------
# Salary Tier Table
# -----------------------------
st.subheader("📊 Country Salary Bands")

st.dataframe(
    filtered_df.sort_values(
        ["salary_tier", "adjusted_salary_index"],
        ascending=[True, False]
    ),
    use_container_width=True
)

# -----------------------------
# Country Benchmarking Tool
# -----------------------------
st.subheader("🌐 Country Salary Multiplier")

country_row = multipliers_df[
    multipliers_df["country"] == selected_country
].iloc[0]

st.markdown(
    f"""
    **{selected_country} Compensation Guidance**

    - Salary Tier: **{country_row['salary_tier']}**
    - Recommended Global Multiplier: **{country_row['salary_multiplier']}×**
    - Median Local Salary (USD): **${int(country_row['median_salary_usd']):,}**
    """
)

# -----------------------------
# Strategic Insights
# -----------------------------
st.subheader("🧠 Strategic Insights")

st.markdown(
    """
    - Countries in **Tier 3–4** often provide strong talent value when adjusted for purchasing power.
    - Cost-of-living alone is insufficient; purchasing power reveals hidden competitiveness.
    - Salary multipliers enable consistent global offers without region-by-region negotiation.
    """
)

# -----------------------------
# Footer
# -----------------------------
st.divider()
st.caption(
    "Built for global-first companies • Transparent • Data-driven • Reproducible"
)
