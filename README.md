# Nike Sales Data Analysis

> End-to-end exploratory data analysis on a real-world (intentionally messy) Nike sales dataset covering 2,500 orders across Indian cities (2023–2025).

## Tech Stack
![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-green?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-1.x-yellow?logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12+-lightblue)

---

## Project Structure

```
Nike-Sales-Data-Analysis/
├── data/
│   ├── raw/                  ← original uncleaned CSV
│   └── processed/            ← cleaned CSV (output of notebook 01)
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_time_series.ipynb
│   ├── 04_advanced_analysis.ipynb
│   └── 05_insights_summary.ipynb
├── outputs/
│   ├── figures/              ← saved plots
│   └── reports/
├── src/
│   └── utils.py              ← helper functions
├── requirements.txt
└── README.md
```

---

## Key Challenges in the Dataset

- Multiple date formats (`YYYY-MM-DD`, `DD-MM-YYYY`, `YYYY/MM/DD`)
- Duplicate Order IDs
- Inconsistent city names (`bengaluru`, `Bangalore`, `hyderbad`, `Hyd`)
- Negative `Units_Sold` (potential returns)
- `Discount_Applied` values > 1 (data errors)
- Missing values across multiple columns

---

## Notebooks Overview

| # | Notebook | What it does |
|---|---|---|
| 01 | Data Cleaning | Fixes all data quality issues |
| 02 | EDA | Sales by product, region, channel, gender |
| 03 | Time Series | Monthly trends & seasonality |
| 04 | Advanced Analysis | Correlation, discount impact, profit margins |
| 05 | Insights Summary | Key KPIs and business recommendations |

---

## Key Findings

Based on the [summary report](file:///c:/Users/Admin/Desktop/Projects/Data%20Analysis/outputs/reports/summary_report.md) generated from the analysis:

- **Sales Performance**: Total revenue reached **₹678,466.60** across 2,386 valid orders, with **77.2%** of orders being profitable.
- **Top Product Line**: **Running** products outperformed all others, delivering an outstanding ROI of **+874.41%**. By contrast, the **Training** line had the lowest ROI (+366.39%) and the highest return rates.
- **Regional Demand**: **Kolkata** is the top-performing region by overall revenue.
- **Channel Profitability**: While the **Online** channel drives the highest volume and revenue, the **Retail** channel maintains a higher average profitability per transaction.
- **Data Integrity**: Successfully resolved major issues including 3 inconsistent date formats, negative units sold, outlier/invalid discounts, duplicate order entries, and identified a pipeline issue causing 2,227 zero-revenue records.

---

## How to Run

```bash
git clone https://github.com/devam1912/nike-sales-data-analysis.git
cd nike-sales-data-analysis
pip install -r requirements.txt
python run_all.py
```

Open notebooks in the `notebooks/` directory in sequence, or run `python run_all.py` to run the entire pipeline and generate outputs.

---

## Dataset

- **Source**: A simulated, intentionally messy Nike Sales dataset representing 2,500 orders across major Indian cities (2023–2025).
- **Purpose**: Designed to test end-to-end data cleaning pipelines and exploratory data analysis techniques.

