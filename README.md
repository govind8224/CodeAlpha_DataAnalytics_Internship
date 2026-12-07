# CodeAlpha Data Analytics Internship

This repository contains my completed projects and deliverables for the **CodeAlpha Data Analytics Internship**, organized inside a single workspace (`CodeAlpha_DataAnalytics_Internship`).

## Internship Overview
- **Program:** CodeAlpha — Data Analytics Internship
- **Core Stack:** Python (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`), Jupyter Notebook, Git & GitHub
- **Deliverables Workflow:**
  - Share internship status on LinkedIn tagging `@CodeAlpha`
  - Maintain clean source code and artifacts on GitHub
  - Publish a video walkthrough on LinkedIn with the repository link
  - Submit completed work via the official CodeAlpha submission form

---

## Completed Tasks

### Task 2: Exploratory Data Analysis (EDA) — `Task2_Exploratory_Data_Analysis/`
Performed end-to-end exploratory data analysis on the **Diwali Sales Dataset** (`11,251` initial rows cleaned to `11,231` rows across `13` standardized columns):
- **Data Audit & Cleaning:** Removed `Status` and `unnamed1` (`100%` null), dropped `8` exact duplicate rows and `12` rows missing `Amount`, cast `Amount` to `int64`, normalized column names to `snake_case`, and saved the cleaned dataset to `data/cleaned/diwali_sales_cleaned.csv`.
- **Distributions & Outliers:** Identified right-skewness in `amount` (mean `9,454.08` vs. median `8,109.00`) with `17` upper IQR outliers above `23,529.25`, while `orders` stayed within `1–4` (`0` outliers).
- **Segment & Category Breakdowns:** Found Female (`F`) customers account for `7,828` records (`74,307,679` total spend), `26–35` is the top age segment by record count (`4,536`) and total spend (`42,581,767`), `Food` leads total spend (`33,933,883`), `Auto` leads average spend per record (`20,156.68`), and `Uttar Pradesh` leads state-level spend (`19,346,055`).
- **Correlation & Hypothesis Testing:** Found near-zero linear correlations across `age`, `orders`, and `amount` (`r` between `-0.013` and `0.030`), and a two-sided Mann-Whitney U test comparing `F` (median `8,114.50`) vs. `M` (median `8,096.00`) `amount` yielded `U = 13,515,778.50` and `p = 0.2135` (`> 0.05`, not statistically significant at `alpha = 0.05`).
- **Visualizations:** Generated diagnostic charts in `outputs/figures/` (`amount_distribution_outliers.png`, `top_categories_amount.png`, and `numeric_correlation.png`).

---

## Workspace Structure

```text
CodeAlpha_DataAnalytics_Internship/
├── README.md
├── requirements.txt
└── Task2_Exploratory_Data_Analysis/
    ├── data/
    │   ├── raw/
    │   │   └── Diwali Sales Data.csv
    │   └── cleaned/
    │       └── diwali_sales_cleaned.csv
    ├── outputs/
    │   └── figures/
    │       ├── amount_distribution_outliers.png
    │       ├── top_categories_amount.png
    │       └── numeric_correlation.png
    ├── eda_analysis.ipynb
    ├── eda_pipeline.py
    └── README.md