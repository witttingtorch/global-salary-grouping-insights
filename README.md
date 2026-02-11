# 🌍 Global Salary Grouping Insights

**A production-grade, data-driven framework for equitable global compensation**

This repository implements a **transparent, reproducible, and business-aligned system** for grouping countries into **global salary tiers** using economic and compensation data. It is intentionally designed to resemble **real internal analytics tooling** used by remote-first companies, global payroll platforms, and HR/Finance teams operating at scale.

The goal is simple but non-trivial: **pay people fairly across borders without relying on arbitrary regional rules**.

---

## 🎯 Problem Statement (Why This Exists)

Global hiring introduces structural compensation challenges:

1. **Market competitiveness** – attracting talent without systematically overpaying
2. **Internal equity** – ensuring similar roles receive comparable *real* compensation
3. **Explainability** – clearly justifying offers to leadership, candidates, and auditors

In practice, many organizations rely on blunt heuristics such as geographic regions (e.g. EMEA vs APAC). These approaches break down because **nominal salaries do not reflect real purchasing power**.

**This project answers the core question:**

> *How can global salary tiers be constructed using data that is fair, defensible, and explainable?*

---

## 🧠 Solution Overview (What We Built)

We build a **Purchasing-Power–Adjusted Compensation Framework** that combines salary data with economic context and translates it into **actionable global salary bands**.

At a high level, the system:

* Adjusts salaries for cost of living
* Integrates multiple economic signals
* Uses clustering to discover natural compensation groups
* Converts results into **salary tiers and multipliers** usable by HR and Finance

The outcome is not just analysis, but a **decision-support system**.

---

## 🗂️ Data Signals (What Informs the Model)

Rather than relying on a single metric, the framework integrates multiple signals:

* **Median tech salaries (USD)** – baseline market compensation
* **Cost of living indices** – purchasing power adjustment
* **Income per capita** – broader economic context
* **Currency normalization** – consistent USD baseline

Using multiple signals reduces bias and avoids misleading conclusions that arise when cost of living or salary is considered in isolation.

> ⚠️ The repository intentionally uses **synthetic but economically realistic data** for reproducibility and licensing safety. The pipeline is designed to be drop-in compatible with licensed or internal datasets.

---

## 🧮 Methodology (How It Works)

### 1️⃣ Purchasing Power Adjustment

We compute a purchasing-power–adjusted salary metric:

```
Adjusted Salary Index = Median Salary (USD) / Cost of Living Index
```

This converts nominal compensation into **real earning power**, enabling meaningful cross-country comparison.

---

### 2️⃣ Feature Normalization

All numeric features are standardized using **z-score normalization**. This ensures that no single feature (e.g. salary magnitude) dominates the clustering process due to scale alone.

---

### 3️⃣ Country Clustering into Salary Tiers

Countries are clustered using **K-Means** on normalized economic features. Clusters are then **ranked by purchasing power** and mapped into interpretable tiers:

* **Tier 1 – Top Global Markets**
* **Tier 2 – Strong Global Markets**
* **Tier 3 – Emerging Competitive Markets**
* **Tier 4 – Cost-Optimized Markets**

This preserves statistical rigor while producing labels that are meaningful to non-technical stakeholders.

---

### 4️⃣ Salary Multipliers (Operational Output)

Each country is assigned a **salary multiplier** relative to a reference market (default: United States).

Interpretation:

* `1.00` → equivalent purchasing power to reference market
* `0.70` → ~70% of reference market purchasing power

These multipliers allow organizations to issue **consistent, policy-driven offers** without renegotiating compensation logic country by country.

---

## 📊 Outputs (What You Get)

Running the full pipeline produces:

* Country → **salary tier assignments**
* Country → **salary multipliers**
* Tier-level executive summary statistics
* Dashboard-ready CSV outputs
* Interactive Streamlit application

All outputs are explicitly designed to support **real compensation decisions**, not exploratory analysis alone.

---

## 🖥️ Interactive Dashboard

The Streamlit dashboard translates analytical results into an executive-friendly interface. Users can:

* Visualize global salary tiers
* Compare cost of living vs real purchasing power
* Benchmark individual countries
* Explore trade-offs in global compensation strategy

### 📸 Dashboard Screenshots

> Screenshots are generated after running the pipeline locally.

**Global Salary Landscape**
![Global Salary Scatter](outputs/figures/dashboard_global_scatter.png)

**Country Salary Bands Table**
![Salary Bands Table](outputs/figures/dashboard_salary_table.png)

**Country Compensation Benchmark**
![Country Benchmark](outputs/figures/dashboard_country_benchmark.png)

Run locally:

```bash
streamlit run dashboards/app.py
```

---

## 📁 Repository Structure (Engineering Discipline)

```
global-salary-grouping-insights/
├── data/           # raw and processed datasets (git-ignored)
├── notebooks/      # analytical exploration and validation
├── src/            # reusable, production-grade Python modules
├── outputs/        # final tables, figures, and reports
├── dashboards/     # Streamlit application
├── tests/          # unit tests (pytest)
├── run_pipeline.py # end-to-end pipeline runner
├── README.md
├── requirements.txt
└── .gitignore
```

This structure mirrors how analytics systems are organized inside mature product and data teams.

---

## 🧪 Testing & Reliability

All core logic is covered by **unit tests**:

```bash
pytest tests/ -v
```

Test coverage includes:

* Salary index correctness
* Normalization integrity
* Clustering behavior and tier ordering
* Failure modes and edge cases

This ensures the system is **auditable, reproducible, and safe to extend**.

---

## 🧠 Skills Demonstrated

This project demonstrates capability across:

* Applied statistics & feature engineering
* Unsupervised learning and segmentation
* Labor economics & compensation strategy
* Modular, maintainable Python engineering
* Test-driven analytics development
* Business-focused analytical storytelling

---

## 🚀 Practical Use Cases

The framework directly applies to:

* Global payroll and EOR platforms
* Remote-first hiring strategies
* Compensation benchmarking
* Finance-led workforce planning
* Executive compensation reviews

---

## 🔮 Future Extensions

Planned or possible enhancements:

* PPP-based adjustments (beyond cost of living)
* Region-specific reference markets
* Salary confidence intervals and uncertainty bands
* Time-based drift and market change detection
* Automated compensation policy reports

---

## 📌 Final Note

This repository is **deliberately engineered** to reflect how real global compensation systems are built and evaluated.

It prioritizes:

* Transparency over heuristics
* Reproducibility over ad-hoc analysis
* Business impact over academic complexity

If you are building, evaluating, or operating global compensation frameworks, this project provides a **credible, extensible foundation**.
