<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1d4ed8,100:0f766e&height=175&section=header&text=CodeAlpha%20Data%20Analytics%20Internship&fontSize=34&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=Exploratory%20Data%20Analysis%20%7C%20Data%20Visualization%20%7C%20Reproducible%20Pipelines&descAlignY=60&descSize=15" width="100%" alt="CodeAlpha Data Analytics Internship Banner"/>
</p>

<p align="center">
  <a href="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&pause=1000&color=38BDF8&center=true&vCenter=true&width=720&lines=Python+%7C+Pandas+%7C+NumPy+%7C+SciPy;Exploratory+Data+Analysis+(EDA)+%26+Hypothesis+Testing;Interactive+Plotly+%26+Matplotlib+Data+Visualizations">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&pause=1000&color=38BDF8&center=true&vCenter=true&width=720&lines=Python+%7C+Pandas+%7C+NumPy+%7C+SciPy;Exploratory+Data+Analysis+(EDA)+%26+Hypothesis+Testing;Interactive+Plotly+%26+Matplotlib+Data+Visualizations" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Internship-CodeAlpha-1d4ed8?style=for-the-badge" alt="CodeAlpha"/>
  <img src="https://img.shields.io/badge/Domain-Data%20Analytics-0f766e?style=for-the-badge" alt="Data Analytics"/>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Status-Active-16a34a?style=for-the-badge" alt="Status"/>
</p>

---

## Overview

This repository contains my **CodeAlpha Data Analytics Internship** deliverables centered on the **Diwali Sales Dataset** (`Diwali_Sales_Data.csv`), covering deterministic data cleaning, descriptive and non-parametric statistical analysis, outlier attribution, hypothesis testing, and data visualization.

### Key Highlights at a Glance
* **Cleaned Dataset Scope:** **11,243** records across **13** standardized `snake_case` columns (reduced from **11,251** rows × **15** raw columns after removing **8** duplicates and dropping 100%-empty `Status` and `unnamed1` columns)[cite: 48].
* **Revenue & Order Scale:** **₹106,178,828.43** total sales across **27,981** orders, with a median transaction spend of **₹8,109.00** (`IQR = ₹7,234.50`, right-skewed at `0.56`)[cite: 48].
* **Core Insight (Volume vs. Ticket Size):** Female shoppers generate **69.98%** of total revenue (**₹74.31M**), while per-transaction spend distributions are statistically indistinguishable between genders (`Mann-Whitney U` $p = 0.2135$)[cite: 29, 34].
* **Outlier Attribution:** All **17** high-spend IQR outliers (`> ₹23,529.25`) trace to **`Auto`** purchases, and all **283** senior `age` outliers (`68–92` years) belong to the **`55+`** age cohort[cite: 29, 48].

---

## Repository Structure

```text
CodeAlpha_DataAnalytics_Internship/
├── CodeAlpha_Task2_Diwali_Sales_EDA/
│   ├── data/
│   │   └── cleaned/
│   │       └── diwali_sales_data_cleaned.csv
│   ├── notebooks/
│   │   └── diwali_sales_data_eda.ipynb
│   ├── charts/
│   │   ├── 01_primary_distribution.png
│   │   ├── 02_top_category_breakdown.png
│   │   ├── 03_correlation_heatmap.png
│   │   └── 04_business_drivers.png
│   ├── reports/
│   │   ├── EDA_Findings_Report.pdf
│   │   └── eda_summary.json
│   ├── scripts/
│   │   └── eda_pipeline.py
│   ├── requirements.txt
│   └── README.md
├── Task3_Data_Visualization/
│   ├── data/
│   ├── outputs/
│   │   └── figures/
│   ├── visualization.ipynb
│   ├── visualization.py
│   └── README.md
└── README.md