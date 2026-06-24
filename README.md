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

*(Fill this in after completing your analysis)*

- 
- 
- 

---

## How to Run

```bash
git clone https://github.com/YOUR_USERNAME/Nike-Sales-Data-Analysis.git
cd Nike-Sales-Data-Analysis
pip install -r requirements.txt
jupyter notebook
```

Open notebooks in order starting from `01_data_cleaning.ipynb`.

---

## Dataset

Source: [Kaggle / your source here]
