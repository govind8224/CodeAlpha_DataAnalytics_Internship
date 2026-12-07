# 📊 Exploratory Data Analysis (EDA) — Diwali Sales Insights

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Matplotlib & Seaborn](https://img.shields.io/badge/Visualization-Matplotlib%20%7C%20Seaborn-orange)
![SciPy](https://img.shields.io/badge/Statistics-SciPy-8CAAE6?logo=scipy&logoColor=white)
![Internship](https://img.shields.io/badge/CodeAlpha-Data%20Analytics%20Internship-success)

> **Task 2 — CodeAlpha Data Analytics Internship**  
> A structured Exploratory Data Analysis (EDA) examining customer demographics, regional demand, product category performance, data anomalies, and statistical spending patterns across **11,231 cleaned retail transactions**.

---

## 🎯 Business Questions Explored

1. **Data Quality & Integrity:** What structural issues, missing records, or duplicate transactions exist in the raw sales dataset?
2. **Spend Distribution & Outliers:** How is transaction `amount` distributed, and are there extreme outliers or unusual edge cases in `age`, `orders`, or `amount`?
3. **Customer & Geographic Drivers:** Which gender segments, age brackets, states, and zones generate the highest transaction volume and total revenue?
4. **Category Dynamics:** How do product categories compare across order count, total revenue, and average order value (AOV)?
5. **Statistical Hypothesis Validation:** Do `age`, `orders`, and `amount` correlate linearly, and is there a statistically significant difference in per-transaction spending between Female (`F`) and Male (`M`) buyers?

---

## 🗂️ Repository Structure

```text
CodeAlpha_Exploratory_Data_Analysis/
├── data/
│   ├── raw/
│   │   └── Diwali Sales Data.csv          # Original dataset (11,251 rows × 15 columns)
│   └── cleaned/
│       └── diwali_sales_cleaned.csv       # Processed dataset (11,231 rows × 13 columns)
├── outputs/
│   └── figures/
│       ├── amount_distribution_outliers.png
│       ├── top_categories_amount.png
│       └── numeric_correlation.png
├── eda_analysis.ipynb                     # Step-by-step documented Jupyter Notebook
├── requirements.txt                       # Python dependencies
└── README.md                              # Project documentation & findings
```

---

## 🧹 Data Cleaning & Preparation Summary

| Step | Action Taken | Impact on Dataset |
| :--- | :--- | :--- |
| **1. Empty Columns** | Dropped `Status` and `unnamed1` (`100%` null values) | Reduced columns from `15` → `13` |
| **2. Deduplication** | Removed exact duplicate records | Reduced rows from `11,251` → `11,243` (`-8` rows) |
| **3. Missing Values** | Dropped records with null `Amount` (`0.11%`) | Reduced rows from `11,243` → `11,231` (`-12` rows) |
| **4. Standardization** | Converted `amount` from `float64` to `int64` & normalized headers to `snake_case` | `0` nulls remaining; analysis-ready schema |

---

## 🔍 Key Analytical Findings

### 1. Volume vs. Spending Power (Statistical Hypothesis Test)
* **Observation:** Female (`F`) shoppers account for **69.7%** of all transactions (`7,828` rows; total spend **₹74.31M**) compared to Male (`M`) shoppers (`3,403` rows; total spend **₹31.87M**).
* **Statistical Validation:** A two-sided **Mann-Whitney U test** comparing per-row `amount` between `F` (median: **₹8,114.50**) and `M` (median: **₹8,096.00**) yielded **$U = 13,515,778.50$** and **$p = 0.2135$** ($\alpha = 0.05$).
* **Takeaway:** There is **no statistically significant difference** in per-transaction spending between genders. Higher female revenue is driven by **higher purchase frequency/volume**, not larger individual ticket sizes.

### 2. Spend Skewness & Outlier Detection
* **Right-Skewed Revenue:** `amount` spans **₹188 to ₹23,952**, with a mean (**₹9,454.08**) noticeably higher than the median (**₹8,109.00**).
* **IQR Anomaly Check:** Using the $1.5 \times \text{IQR}$ rule ($\text{Q1} = 5,443.0$, $\text{Q3} = 12,677.5$, upper fence $= 23,529.25$), **17 high-value outliers** were identified in `amount`, while `orders` remained bounded between **1 and 4** (`0` outliers).
* **Schema Note:** Customer `age` spans **12 to 92** (median **33**), where minimum age `12` falls inside the bucket labeled `0-17`.

### 3. Demographic & Regional Concentration
* **Top Age Segment:** The **26–35** group leads overall revenue (**₹42.58M** across `4,536` rows), while **51–55** records the highest average spend per transaction (**₹9,937.16**).
* **Top Regions:** **Central Zone** (`4,287` rows) and **Southern Zone** (`2,693` rows) dominate volume. At the state level, **Uttar Pradesh** (**₹19.35M**), **Maharashtra** (**₹14.40M**), and **Karnataka** (**₹13.52M**) lead total sales.

### 4. Product Category Trade-offs (Volume vs. Ticket Size)
* **Highest Revenue:** `Food` (**₹33.93M** across `2,490` rows).
* **Highest Order Count:** `Clothing & Apparel` (`2,653` rows, **₹16.48M**).
* **Highest Average Order Value:** `Auto` (**₹20,156.68** avg) and `Furniture` (**₹15,454.69** avg) generate high per-item revenue despite smaller order counts.

### 5. Feature Correlation
* Linear correlation coefficients across `age`, `orders`, and `amount` lie between **$-0.013$ and $0.030$**, confirming that customer age and item count per line do not linearly predict spend.

---

## 📈 Diagnostic Visuals

| Spend Distribution & Outliers | Top Product Categories | Feature Correlation |
| :---: | :---: | :---: |
| ![Distribution & Boxplot](outputs/figures/amount_distribution_outliers.png) | ![Top Categories](outputs/figures/top_categories_amount.png) | ![Correlation Heatmap](outputs/figures/numeric_correlation.png) |

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/CodeAlpha_Exploratory_Data_Analysis.git
   cd CodeAlpha_Exploratory_Data_Analysis
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook eda_analysis.ipynb
   ```

---

## 💡 Actionable Recommendations

* **Retention Campaigns for Core Buyers:** Focus loyalty and repeat-purchase offers on **26–35-year-old shoppers** in **Uttar Pradesh, Maharashtra, and Karnataka**, where transaction density is highest.
* **Cross-Sell High-Margin Categories:** Bundle high-frequency `Food` and `Clothing & Apparel` purchases with promotional offers for high-ticket categories like `Electronics & Gadgets` and `Footwear & Shoes`.

---

*Completed as part of the **CodeAlpha Data Analytics Internship**.*