&lt;div align=&quot;center&quot;&gt;

&lt;img src=&quot;assets/hero_banner.svg&quot; alt=&quot;CodeAlpha Task 3: Diwali Sales Data Visualization Studio&quot; width=&quot;100%&quot; /&gt;

<br/>








<br/>

**Dataset:** `diwali_sales_cleaned.csv` (`11,231` transactions × `13` columns, `0` missing values)  
**Perspective:** Visual storytelling across product categories, customer demographics, regions, and occupations to support Diwali campaign decision-making

&lt;/div&gt;

<br/>

&lt;img src=&quot;assets/kpi_strip.svg&quot; alt=&quot;Executive KPI Summary&quot; width=&quot;100%&quot; /&gt;

<br/>

&lt;img src=&quot;assets/divider.svg&quot; alt=&quot;Divider&quot; width=&quot;100%&quot; /&gt;

## Task Brief

- Transform raw Diwali sales data into clear, visual formats (charts, graphs, and an interactive dashboard).
- Use **Matplotlib**, **Seaborn**, and **Plotly.js** to design visuals that enhance understanding and reveal insights clearly.
- Craft compelling data stories that support business decision-making and build a strong analytics portfolio.

## Executive KPI Summary

| Metric | Value |
| :--- | ---: |
| **Total Revenue (`amount`)** | **₹106,178,825 (₹106.18M)** |
| **Total Orders (`orders`)** | **27,955** |
| **Transactions** | **11,231** |
| **Unique Customers (`user_id`)** | **3,752** |
| **Unique Products (`product_id`)** | **2,350** |
| **Mean / Median Transaction** | **₹9,454.08 / ₹8,109** |

<br/>

&lt;div align=&quot;center&quot;&gt;

### Animated Revenue Spotlight

&lt;img src=&quot;charts/diwali_sales_story.gif&quot; alt=&quot;Animated Top 8 Product Categories by Revenue&quot; width=&quot;88%&quot; /&gt;

&lt;/div&gt;

<br/>

&lt;img src=&quot;assets/divider.svg&quot; alt=&quot;Divider&quot; width=&quot;100%&quot; /&gt;

## Key Visual Insights & Data Stories

1. **Right-Skewed Spending Profile:** Transaction amounts have a mean of **₹9,454.08**, median of **₹8,109**, IQR of **₹7,234** (₹5,443–₹12,678), skewness of **0.557**, and **17** upper-fence outliers above ₹23,529.
2. **Product Category Concentration (Volume vs. Value):** Top 4 categories drive **76.85%** of revenue—**Food** (₹33.93M, 32.0%), **Clothing & Apparel** (₹16.48M, 15.5%), **Electronics & Gadgets** (₹15.61M, 14.7%), and **Footwear & Shoes** (₹15.58M, 14.7%). Although **Clothing & Apparel** leads in order volume (6,627 orders), **Food** generates **2.06×** more revenue due to its much higher median ticket (₹15,232 vs. ₹6,919).
3. **Core Buyer Persona:** **Female shoppers** contribute **70.0%** of total revenue (₹74.31M), and **ages 26–35** account for **40.1%** (₹42.58M). Ages **18–45** combined drive **77.2%** of festive sales.
4. **Geographic & Occupational Hotspots:** **Central Zone** leads at **39.2%** (₹41.57M), while **Uttar Pradesh** (18.2%), **Maharashtra** (13.6%), **Karnataka** (12.7%), and **Delhi** (10.9%) generate **55.5%** of revenue. By profession, **IT Sector** (13.9%), **Healthcare** (12.3%), **Aviation** (11.9%), and **Banking** (10.1%) make up **48.2%** of total sales.
5. **Categorical Drivers Over Linear Scaling:** Near-zero Spearman correlations (`|r| <= 0.038`) confirm that spending is driven by **category, region, gender, age bracket, and occupation** rather than linear numeric trends.

## Actionable Business Recommendations

- **Inventory & Merchandising:** Stock high-demand festive assortments in **Food**, **Clothing & Apparel**, **Electronics & Gadgets**, and **Footwear & Shoes**, prioritizing fulfillment hubs in **UP, Maharashtra, Karnataka, and Delhi**.
- **Targeted Campaign Strategy:** Center Diwali ad creative and loyalty offers on **female shoppers aged 26–45**, with corporate/affinity promotions tailored to **IT, Healthcare, Aviation, and Banking** professionals.
- **Basket-Size Uplift:** Bundle high-frequency **Clothing & Apparel** orders with higher-margin **Food** or **Footwear** festive combos to lift median order value.

<br/>

&lt;img src=&quot;assets/divider.svg&quot; alt=&quot;Divider&quot; width=&quot;100%&quot; /&gt;

## Visual Gallery

&lt;details open&gt;
&lt;summary&gt;&lt;b&gt;1. Transaction Amount Distribution &amp;amp; Outlier Profile&lt;/b&gt;&lt;/summary&gt;
<br/>

&lt;p align=&quot;center&quot;&gt;&lt;img src=&quot;charts/01_distribution_overview.png&quot; alt=&quot;Distribution Overview&quot; width=&quot;95%&quot; /&gt;&lt;/p&gt;
&lt;/details&gt;

&lt;details open&gt;
&lt;summary&gt;&lt;b&gt;2. Product Category Performance: Revenue vs. Median Ticket&lt;/b&gt;&lt;/summary&gt;
<br/>

&lt;p align=&quot;center&quot;&gt;&lt;img src=&quot;charts/02_top_segments_comparison.png&quot; alt=&quot;Top Product Categories&quot; width=&quot;95%&quot; /&gt;&lt;/p&gt;
&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;&lt;b&gt;3. Demographic Cross-Breakdown (Age Group, Gender &amp;amp; Marital Status)&lt;/b&gt;&lt;/summary&gt;
<br/>

&lt;p align=&quot;center&quot;&gt;&lt;img src=&quot;charts/03_segment_cross_breakdown.png&quot; alt=&quot;Demographic Breakdown&quot; width=&quot;95%&quot; /&gt;&lt;/p&gt;
&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;&lt;b&gt;4. Top States &amp;amp; Occupations by Total Revenue&lt;/b&gt;&lt;/summary&gt;
<br/>

&lt;p align=&quot;center&quot;&gt;&lt;img src=&quot;charts/04_regional_and_occupation_story.png&quot; alt=&quot;Regional and Occupation Story&quot; width=&quot;95%&quot; /&gt;&lt;/p&gt;
&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;&lt;b&gt;5. Spearman Correlation Matrix &amp;amp; Zone Revenue Share&lt;/b&gt;&lt;/summary&gt;
<br/>

&lt;p align=&quot;center&quot;&gt;&lt;img src=&quot;charts/05_correlation_and_relationships.png&quot; alt=&quot;Correlation and Zone Breakdown&quot; width=&quot;95%&quot; /&gt;&lt;/p&gt;
&lt;/details&gt;

<br/>

&lt;img src=&quot;assets/divider.svg&quot; alt=&quot;Divider&quot; width=&quot;100%&quot; /&gt;

## Interactive Dashboard

- Open [charts/interactive\_overview.html](https://www.google.com/search?q=charts%2Finteractive_overview.html) in any modern web browser to explore the interactive **Plotly.js Diwali Sales Dashboard** with live **Zone filtering**, KPI cards, and hover tooltips.

## Folder Structure

```text
CodeAlpha_Task3_Data_Visualization/
├── assets/
│   ├── hero_banner.svg
│   ├── kpi_strip.svg
│   └── divider.svg
├── data/
│   └── diwali_sales_cleaned.csv
├── charts/
│   ├── 01_distribution_overview.png
│   ├── 02_top_segments_comparison.png
│   ├── 03_segment_cross_breakdown.png
│   ├── 04_regional_and_occupation_story.png
│   ├── 05_correlation_and_relationships.png
│   ├── diwali_sales_story.gif
│   └── interactive_overview.html
├── notebooks/
│   └── diwali_sales_cleaned_visualization.ipynb
├── scripts/
│   └── viz_pipeline.py
└── README.md
```

&lt;div align=&quot;center&quot;&gt;
<br/>

&lt;img src=&quot;assets/divider.svg&quot; alt=&quot;Footer Divider&quot; width=&quot;100%&quot; /&gt;
&lt;sub&gt;Built with Python, Matplotlib, Seaborn, Plotly.js &amp;amp; Data Visualization Studio • CodeAlpha Data Analytics Internship&lt;/sub&gt;
&lt;/div&gt;
