<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1d4ed8,100:0f766e&height=175&section=header&text=CodeAlpha%20Internship%20%E2%80%94%20Task%202%20EDA&fontSize=32&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=Diwali%20Sales%20Dataset%20%7C%20Data%20Cleaning%2C%20Statistics%20%26%20Hypothesis%20Testing&descAlignY=60&descSize=14" width="100%" alt="CodeAlpha Task 2 EDA Banner"/>
</p>

<p align="center">
  <a href="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=17&pause=1000&color=38BDF8&center=true&vCenter=true&width=740&lines=11%2C243+Clean+Rows+%C3%97+13+snake_case+Columns;Kruskal-Wallis+H+%26+Mann-Whitney+U+Hypothesis+Tests;Outlier+Root-Cause+Audit+(Auto+%26+55%2B+Cohorts)">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=17&pause=1000&color=38BDF8&center=true&vCenter=true&width=740&lines=11%2C243+Clean+Rows+%C3%97+13+snake_case+Columns;Kruskal-Wallis+H+%26+Mann-Whitney+U+Hypothesis+Tests;Outlier+Root-Cause+Audit+(Auto+%26+55%2B+Cohorts)" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/CodeAlpha-Task%202%20EDA-1d4ed8?style=for-the-badge" alt="CodeAlpha Task 2"/>
  <img src="https://img.shields.io/badge/Dataset-Diwali%20Sales-0f766e?style=for-the-badge" alt="Diwali Sales"/>
  <img src="https://img.shields.io/badge/Clean%20Rows-11%2C243-2563eb?style=for-the-badge" alt="Clean Rows"/>
  <img src="https://img.shields.io/badge/Executed%20Notebook-Ready-16a34a?style=for-the-badge" alt="Executed Notebook"/>
</p>

# CodeAlpha Data Analytics Internship — Task 2: Exploratory Data Analysis (EDA)

**Dataset Analyzed:** `Diwali_Sales_Data.csv`  
**Analytical Perspective & Goal:** CodeAlpha Internship — Task 2: Exploratory Data Analysis

## 1. Project / Task Scope

TASK 2: Exploratory Data Analysis (EDA): Ask meaningful questions about the dataset before analysis; Explore the data structure, including variables and data types; Identify trends, patterns and anomalies within the data; Test hypotheses and validate assumptions using statistics and visualization; Detect potential data issues or problems to address in further analysis.

## 2. Pre-Analysis Meaningful Business Questions

1. **Segment Volume vs. Ticket-Size Drivers:** Which segments across `gender`, `age_group`, `state`, `zone` generate the largest share of `amount`, and is their leadership driven by higher transaction frequency or larger per-record ticket size?
2. **Distributions & Multi-Modal Price/Value Tiers:** Are `age`, `marital_status`, `orders`, `amount` normally distributed or skewed/multi-modal across distinct operational tiers, requiring non-parametric rank statistics?
3. **Feature Relationships & Statistical Significance:** Do continuous variables correlate monotonically with `amount`, and do group differences across `gender`, `age_group`, `state`, `zone` remain statistically significant at alpha = 0.05?
4. **Anomaly & Outlier Root-Cause Attribution:** Are IQR outliers in `age`, `marital_status`, `orders`, `amount` caused by corrupted data-entry errors, or do they trace cleanly to legitimate high-value categories/cohorts?
5. **Data Quality & Modeling Readiness:** What structural data issues (encoding artifacts, null targets, rounding precision, or skew) must be resolved before downstream ML modeling or BI dashboarding?

## 3. Data Engineering & Cleaning Audit

| Metric | Value |
| :--- | :--- |
| **Source Dataset** | `Diwali_Sales_Data.csv` |
| **Raw Dimensions** | 11,251 rows × 15 columns |
| **Cleaned Dimensions** | 11,243 rows × 13 columns |
| **Duplicates Removed** | 8 |
| **Dropped Empty/Index Columns** | Status, unnamed1 |
| **Whitespace / Encoding Fixes** | 813 cleaned (`latin1` -> `utf-8`) |

## 4. Key Statistical & Hypothesis Findings

- **`age`:** Mean = **35.4228**, Median = **33.0**, IQR = **16.0** (Min: 12.0, Max: 92.0, Skewness: 1.1829, IQR Outliers: 283 — concentrated in `age_group`: {'55+': 283}).
- **`marital_status`:** Mean = **0.4203**, Median = **0.0**, IQR = **1.0** (Min: 0.0, Max: 1.0, Skewness: 0.3231, IQR Outliers: 0).
- **`orders`:** Mean = **2.4887**, Median = **2.0**, IQR = **2.0** (Min: 1.0, Max: 4.0, Skewness: 0.0204, IQR Outliers: 0).
- **`amount`:** Mean = **9,454.085**, Median = **8,109.0**, IQR = **7,234.5** (Min: 188.0, Max: 23,952.0, Skewness: 0.5569, IQR Outliers: 17 — concentrated in `product_category`: {'Auto': 17}).
- **Correlation (`age` vs `amount`):** Spearman $\rho = 0.038$ | Pearson $r = 0.0304$.
- **Correlation (`marital_status` vs `amount`):** Spearman $\rho = -0.018$ | Pearson $r = -0.0178$.
- **Correlation (`orders` vs `amount`):** Spearman $\rho = -0.013$ | Pearson $r = -0.0126$.
- **Group Test (Kruskal-Wallis H — `product_category` on `amount`):** Statistic = `7332.85`, $p = 0.0$ — Statistically significant ($p < 0.05$).
- **Group Test (Kruskal-Wallis H — `state` on `amount`):** Statistic = `233.88`, $p = 0.0$ — Statistically significant ($p < 0.05$).
- **Group Test (Kruskal-Wallis H — `zone` on `amount`):** Statistic = `75.33`, $p = 0.0$ — Statistically significant ($p < 0.05$).
- **Group Test (Kruskal-Wallis H — `occupation` on `amount`):** Statistic = `31.78`, $p = 0.0043$ — Statistically significant ($p < 0.05$).
- **Group Test (Kruskal-Wallis H — `age_group` on `amount`):** Statistic = `21.78`, $p = 0.0013$ — Statistically significant ($p < 0.05$).
- **Group Test (Mann-Whitney U — `gender` on `amount`):** Statistic = `13515778.5`, $p = 0.2135$ — Not statistically significant ($p \ge 0.05$).

## 5. Key Business Questions Answered

| Dimension | Top Driver | Share | Total | Median |
| :--- | :--- | :---: | :---: | :---: |
| **`gender`** | `F` | 69.98% | 74,307,682.43 | 8,114.5 |
| **`age_group`** | `26-35` | 40.1% | 42,581,768.94 | 8,103.5 |
| **`state`** | `Uttar Pradesh` | 18.22% | 19,346,055.0 | 8,648.5 |
| **`zone`** | `Central` | 39.15% | 41,571,960.45 | 8,416.0 |
| **`occupation`** | `IT Sector` | 13.88% | 14,741,862.0 | 8,076.0 |
| **`product_category`** | `Food` | 31.96% | 33,933,883.5 | 15,232.0 |

## 6. Detected Data Issues for Further Analysis

1. Missing Values in `amount`: 12 rows (0.11%) require pairwise exclusion in EDA and group-median imputation or dropping before supervised ML.
2. Fractional Precision Anomaly in `amount`: 5 rows have decimal fractions (e.g., [23799.99, 20951.5, 20805.45]) while the remainder are whole numbers; verify tax/discount rounding rules.
3. Skewed Target Distribution (`amount` skewness = 0.5569): Avoid Gaussian/OLS linear assumptions; use non-parametric tests and tree-based models (LightGBM, XGBoost, Random Forest).

## 7. Visual Highlights

### 01 Primary Distribution
![01 Primary Distribution](charts/01_primary_distribution.png)

### 02 Top Category Breakdown
![02 Top Category Breakdown](charts/02_top_category_breakdown.png)

### 03 Correlation Heatmap
![03 Correlation Heatmap](charts/03_correlation_heatmap.png)

### 04 Business Drivers
![04 Business Drivers](charts/04_business_drivers.png)

## 8. Repository Structure

```text
├── data/
│   └── cleaned/diwali_sales_data_cleaned.csv
├── notebooks/
│   └── diwali_sales_data_eda.ipynb
├── charts/
├── reports/
│   ├── EDA_Findings_Report.pdf
│   └── eda_summary.json
├── scripts/
│   └── eda_pipeline.py
└── README.md