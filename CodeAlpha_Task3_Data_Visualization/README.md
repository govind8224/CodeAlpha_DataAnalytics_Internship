<div align="center">

<!-- Animated Wave Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:1e3a8a,100:0f766e&height=210&section=header&text=CodeAlpha%20Task%203:%20Data%20Visualization&fontSize=34&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=Diwali%20Sales%20Visual%20Storytelling%20%E2%80%A2%20Python%20%7C%20Matplotlib%20%7C%20Seaborn%20%7C%20Plotly.js&descAlignY=60&descSize=15" width="100%" />

<!-- Animated Typing Subtitle -->
<a href="https://git.io/typing-svg">
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=900&color=1D4ED8&center=true&vCenter=true&width=780&lines=Total+Revenue%3A+%E2%82%B9106.18M+across+27%2C955+Orders;Top+4+Categories+Drive+76.85%25+of+Festive+Sales;Female+Shoppers+(70%25)+%26+Age+26-35+(40.1%25)+Lead+Spending;Interactive+Plotly+Dashboard+%2B+Executed+Jupyter+Notebook" alt="Typing SVG" />
</a>

**Dataset:** `diwali_sales_cleaned.csv` (`11,231` transactions × `13` columns, `0` missing values)

**Perspective:** Visual storytelling across product categories, customer demographics, regions, and occupations to support Diwali campaign decision-making

</div>

## Task Brief

* Transform raw Diwali sales data into clear, visual formats (charts, graphs, and an interactive dashboard).

* Use **Matplotlib**, **Seaborn**, and **Plotly.js** to design visuals that enhance understanding and reveal insights clearly.

* Craft compelling data stories that support business decision-making and build a strong analytics portfolio.

## Executive KPI Summary

| Metric | Value | 
| ----- | ----- | 
| **Total Revenue (`amount`)** | **₹106,178,825 (₹106.18M)** | 
| **Total Orders (`orders`)** | **27,955** | 
| **Transactions** | **11,231** | 
| **Unique Customers (`user_id`)** | **3,752** | 
| **Unique Products (`product_id`)** | **2,350** | 
| **Mean / Median Transaction** | **₹9,454.08 / ₹8,109** | 

## Key Visual Insights & Data Stories

1. **Right-Skewed Spending Profile:** Transaction amounts have a mean of **₹9,454.08**, median of **₹8,109**, IQR of **₹7,234** (₹5,443–₹12,678), skewness of **0.557**, and **17** upper-fence outliers above ₹23,529.

2. **Product Category Concentration (Volume vs. Value):** Top 4 categories drive **76.85%** of revenue—**Food** (₹33.93M, 32.0%), **Clothing & Apparel** (₹16.48M, 15.5%), **Electronics & Gadgets** (₹15.61M, 14.7%), and **Footwear & Shoes** (₹15.58M, 14.7%). Although **Clothing & Apparel** leads in order volume (6,627 orders), **Food** generates **2.06×** more revenue due to its much higher median ticket (₹15,232 vs. ₹6,919).

3. **Core Buyer Persona:** **Female shoppers** contribute **70.0%** of total revenue (₹74.31M), and **ages 26–35** account for **40.1%** (₹42.58M). Ages **18–45** combined drive **77.2%** of festive sales.

4. **Geographic & Occupational Hotspots:** **Central Zone** leads at **39.2%** (₹41.57M), while **Uttar Pradesh** (18.2%), **Maharashtra** (13.6%), **Karnataka** (12.7%), and **Delhi** (10.9%) generate **55.5%** of revenue. By profession, **IT Sector** (13.9%), **Healthcare** (12.3%), **Aviation** (11.9%), and **Banking** (10.1%) make up **48.2%** of total sales.

5. **Categorical Drivers Over Linear Scaling:** Near-zero Spearman correlations (`|r| <= 0.038`) confirm that spending is driven by **category, region, gender, age bracket, and occupation** rather than linear numeric trends.

## Actionable Business Recommendations

* **Inventory & Merchandising:** Stock high-demand festive assortments in **Food**, **Clothing & Apparel**, **Electronics & Gadgets**, and **Footwear & Shoes**, prioritizing fulfillment hubs in **UP, Maharashtra, Karnataka, and Delhi**.

* **Targeted Campaign Strategy:** Center Diwali ad creative and loyalty offers on **female shoppers aged 26–45**, with corporate/affinity promotions tailored to **IT, Healthcare, Aviation, and Banking** professionals.

* **Basket-Size Uplift:** Bundle high-frequency **Clothing & Apparel** orders with higher-margin **Food** or **Footwear** festive combos to lift median order value.

## Visual Gallery

### 1. Transaction Amount Distribution & Outlier Profile

### 2. Product Category Performance: Revenue vs. Median Ticket

### 3. Demographic Cross-Breakdown (Age Group, Gender & Marital Status)

### 4. Top States & Occupations by Total Revenue

### 5. Spearman Correlation Matrix & Zone Revenue Share

## Interactive Dashboard

* Open `charts/interactive_overview.html` in any modern web browser to explore the interactive **Plotly.js Diwali Sales Dashboard** with live **Zone filtering**, KPI cards, and hover tooltips.

## Folder Structure

```
CodeAlpha_Task3_Data_Visualization/
├── data/
│   └── diwali_sales_cleaned.csv
├── charts/
│   ├── 01_distribution_overview.png
│   ├── 02_top_segments_comparison.png
│   ├── 03_segment_cross_breakdown.png
│   ├── 04_regional_and_occupation_story.png
│   ├── 05_correlation_and_relationships.png
│   └── interactive_overview.html
├── notebooks/
│   └── diwali_sales_cleaned_visualization.ipynb
├── scripts/
│   └── viz_pipeline.py
└── README.md

```

<div align="center">

<!-- Animated Wave Footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f766e,50:1e3a8a,100:0f172a&height=110&section=footer" width="100%" />

</div>