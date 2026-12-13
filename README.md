# Supermarket Sales Analytics Dashboard
### Data Visualization & Storytelling

An interactive data analytics and storytelling web application built with **Streamlit** to explore, visualize, and extract actionable business insights from supermarket transaction records.

**Developed by:** Belqes Abdullah Saeed Hussein

## Overview
Raw transaction tables make it difficult to spot patterns, compare branch performance, or understand customer preferences at a glance. This dashboard transforms **1,000 supermarket invoices** into an interactive visual narrative—moving from raw data to clear, decision-ready business insights.

### Key Features
- **Arabic RTL Interface:** Custom CSS styling supporting full Right-to-Left layout and a clean, consistent color palette (`Navy #123B50` & `Teal #159A9C`).
- **Dynamic Multi-Filtering:** Filter all metrics and charts simultaneously by **Branch**, **Product Line**, and **Payment Method**, with smart exclusion logic for accurate side-by-side comparisons.
- **Hybrid Visualization Architecture:** Combines **Plotly** for interactive charts (hover tooltips, zoom, dynamic filtering) with **Seaborn** and **Matplotlib** for statistical distributions and correlation analysis.
- **Automated Data Story:** Dynamically updates key takeaways and narrative summaries based on the selected filters.

## Dataset Information
- **File:** `supermarket_sales.csv`
- **Size:** 1,000 transactions × 17 columns
- **Time Period:** Q1 2019 (January – March 2019)
- **Branches Covered:** Branch A, Branch B, and Branch C
- **Data Quality:** Verified complete and clean (`0` missing values, `0` duplicate records) with parsed datetime formatting for daily and monthly trend analysis.

## Dashboard Structure
1. **نظرة عامة (Overview):**
   - Key Performance Indicators (KPIs): Total Sales (`$322,966.75`), Total Invoices (`1,000`), Average Invoice Value (`$322.97`), and Gross Income (`$15,379.37`).
   - Raw dataset preview (first 10 records).
2. **تحليل المبيعات (Sales Analysis):**
   - *Sales by Product Line* (Horizontal Bar Chart – Plotly)
   - *Daily & Monthly Sales Trends* (Line Charts – Plotly)
   - *Invoice Value Distribution* (Histogram with KDE Curve – Seaborn/Matplotlib)
   - *Quantity vs. Total Sales* (Scatter Plot – Plotly)
3. **تحليل العملاء (Customer Analysis):**
   - *Payment Method Distribution* (Donut Chart – Plotly)
   - *Average Spending by Customer Type* (Bar Chart – Plotly)
   - *Payment Methods by Customer Type* (Stacked Bar Chart – Plotly)
   - *Average Customer Rating by Product Line* (Bar Chart – Plotly)
4. **تحليل الفروع (Branch Analysis):**
   - *Total Sales by Branch* (Bar Chart – Plotly)
   - *Invoice Value Distribution by Branch* (Boxplot – Seaborn/Matplotlib)
   - *Correlation Matrix Between Variables* (Heatmap – Seaborn/Matplotlib)
5. **النتائج والاستنتاجات (Results & Conclusions):**
   - *Top Highlights* & *Dynamic Data Story* summarizing key findings and business recommendations.

## Technologies Used
- **Python 3.8+**
- **Streamlit** – Interactive web dashboard framework
- **Pandas** – Data loading, cleaning, grouping, and datetime processing
- **Plotly Express** – Interactive charts
- **Seaborn & Matplotlib** – Statistical visualizations

## Project Structure
```text
├── app.py                    # Main Streamlit dashboard application
├── supermarket_sales.csv     # Supermarket sales dataset (1,000 records)
└── README.md                 # Project documentation
```

## How to Run Locally
1. **Clone the repository** or ensure all files are in the same folder (`app.py` and `supermarket_sales.csv`).
2. **Install the required libraries:**
   ```bash
   pip install streamlit pandas plotly matplotlib seaborn
   ```
3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```
4. Open the local URL shown in the terminal (usually `http://localhost:8501`) in your browser.