"""
=============================================================
  03_time_series.py
  Nike Sales Data Analysis — Step 3: Time Series Analysis
=============================================================
  Skills used : pandas (datetime), matplotlib
  Input       : data/processed/nike_sales_cleaned.csv
  Output      : outputs/figures/ts_*.png
=============================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.dates as mdates
import seaborn as sns

# ── Paths ─────────────────────────────────────────────────────
BASE    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN   = os.path.join(BASE, "data", "processed", "nike_sales_cleaned.csv")
FIG_DIR = os.path.join(BASE, "outputs", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ── Style ─────────────────────────────────────────────────────
sns.set_theme(style='darkgrid')
plt.rcParams.update({'figure.dpi': 150, 'axes.titlesize': 13,
                     'axes.labelsize': 11, 'xtick.labelsize': 9})

def save(filename):
    path = os.path.join(FIG_DIR, filename)
    plt.savefig(path, bbox_inches='tight')
    plt.close()
    print(f"  ✓ Saved → {filename}")

# ─────────────────────────────────────────────────────────────
# Load Data
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 3 │ TIME SERIES ANALYSIS")
print("="*60)

df = pd.read_csv(CLEAN, parse_dates=['Order_Date'])

# Only work with rows that have a valid date
df_dated = df.dropna(subset=['Order_Date']).copy()
print(f"  Total rows             : {len(df)}")
print(f"  Rows with valid dates  : {len(df_dated)}")

# Date range
print(f"  Date range             : {df_dated['Order_Date'].min().date()} → {df_dated['Order_Date'].max().date()}")
print(f"  Years covered          : {sorted(df_dated['Order_Date'].dt.year.unique())}")

# ─────────────────────────────────────────────────────────────
# Monthly Aggregation
# ─────────────────────────────────────────────────────────────
# Group by Year-Month period
df_dated['YearMonth'] = df_dated['Order_Date'].dt.to_period('M')

monthly = (df_dated.groupby('YearMonth')
                   .agg(Revenue     =('Revenue',    'sum'),
                        Profit      =('Profit',     'sum'),
                        Orders      =('Order_ID',   'count'),
                        Units_Sold  =('Units_Sold', 'sum'))
                   .reset_index())

# Convert Period to timestamp for plotting
monthly['Date'] = monthly['YearMonth'].dt.to_timestamp()
monthly = monthly.sort_values('Date').reset_index(drop=True)

print(f"\n  Monthly data points    : {len(monthly)}")

# ─────────────────────────────────────────────────────────────
# PLOT 1 ─ Monthly Revenue Trend
# ─────────────────────────────────────────────────────────────
print("\n[1/5] Monthly Revenue Trend")

# Rolling 3-month average
monthly['Revenue_3M_Avg'] = monthly['Revenue'].rolling(window=3, center=True).mean()

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(monthly['Date'], monthly['Revenue'],
        color='#4C72B0', lw=1.5, alpha=0.7, marker='o', ms=4, label='Monthly Revenue')
ax.plot(monthly['Date'], monthly['Revenue_3M_Avg'],
        color='#C44E52', lw=2.5, label='3-Month Rolling Avg')
ax.fill_between(monthly['Date'], monthly['Revenue'],
                alpha=0.15, color='#4C72B0')

ax.set_title('Monthly Revenue Trend (with 3-Month Rolling Average)',
             fontsize=14, fontweight='bold', pad=12)
ax.set_xlabel('Month')
ax.set_ylabel('Revenue (₹)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e5:.1f}L'))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
ax.tick_params(axis='x', rotation=45)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.4)

plt.tight_layout()
save('ts_01_monthly_revenue.png')

# Print peak month
peak = monthly.loc[monthly['Revenue'].idxmax()]
print(f"  Peak Revenue Month : {peak['YearMonth']}  ₹{peak['Revenue']:,.0f}")

# ─────────────────────────────────────────────────────────────
# PLOT 2 ─ Monthly Profit Trend
# ─────────────────────────────────────────────────────────────
print("[2/5] Monthly Profit Trend")

monthly['Profit_3M_Avg'] = monthly['Profit'].rolling(window=3, center=True).mean()

fig, ax = plt.subplots(figsize=(14, 6))

# Color-fill profit (green above 0, red below 0)
ax.fill_between(monthly['Date'], monthly['Profit'], 0,
                where=monthly['Profit'] >= 0,
                alpha=0.3, color='#55A868', label='Positive Profit')
ax.fill_between(monthly['Date'], monthly['Profit'], 0,
                where=monthly['Profit'] < 0,
                alpha=0.3, color='#C44E52', label='Negative Profit')
ax.plot(monthly['Date'], monthly['Profit'],
        color='#333333', lw=1.2, alpha=0.8)
ax.plot(monthly['Date'], monthly['Profit_3M_Avg'],
        color='purple', lw=2.5, label='3-Month Rolling Avg')
ax.axhline(0, color='black', lw=0.8, ls='--')

ax.set_title('Monthly Profit Trend', fontsize=14, fontweight='bold', pad=12)
ax.set_xlabel('Month')
ax.set_ylabel('Profit (₹)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e5:.1f}L'))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
ax.tick_params(axis='x', rotation=45)
ax.legend(fontsize=10)

plt.tight_layout()
save('ts_02_monthly_profit.png')

# ─────────────────────────────────────────────────────────────
# PLOT 3 ─ Year-over-Year Comparison
# ─────────────────────────────────────────────────────────────
print("[3/5] Year-over-Year Comparison")

df_dated['Year']  = df_dated['Order_Date'].dt.year
df_dated['Month'] = df_dated['Order_Date'].dt.month

yoy = (df_dated.groupby(['Year', 'Month'])
               .agg(Revenue=('Revenue', 'sum'),
                    Profit =('Profit',  'sum'))
               .reset_index())

years  = sorted(yoy['Year'].unique())
colors = ['#4C72B0', '#DD8452', '#55A868', '#C44E52']
month_labels = ['Jan','Feb','Mar','Apr','May','Jun',
                'Jul','Aug','Sep','Oct','Nov','Dec']

fig, axes = plt.subplots(2, 1, figsize=(14, 10))
fig.suptitle('Year-over-Year Monthly Comparison', fontsize=15, fontweight='bold')

for i, year in enumerate(years):
    data = yoy[yoy['Year'] == year].sort_values('Month')
    axes[0].plot(data['Month'], data['Revenue'],
                 marker='o', ms=5, lw=2,
                 color=colors[i % len(colors)], label=str(year))
    axes[1].plot(data['Month'], data['Profit'],
                 marker='o', ms=5, lw=2,
                 color=colors[i % len(colors)], label=str(year))

for ax, title, ylabel in [(axes[0], 'Revenue', 'Revenue (₹)'),
                           (axes[1], 'Profit',  'Profit (₹)')]:
    ax.set_title(title, fontsize=12)
    ax.set_ylabel(ylabel)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(month_labels)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e5:.0f}L'))
    ax.legend(title='Year', fontsize=9)
    ax.axhline(0, color='black', lw=0.5, ls='--')
    ax.grid(True, alpha=0.4)

plt.tight_layout()
save('ts_03_year_over_year.png')

# ─────────────────────────────────────────────────────────────
# PLOT 4 ─ Monthly Order Volume
# ─────────────────────────────────────────────────────────────
print("[4/5] Monthly Order Volume")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Monthly Order Count & Units Sold', fontsize=14, fontweight='bold')

axes[0].bar(monthly['Date'], monthly['Orders'],
            color='#4C72B0', alpha=0.8, width=20)
axes[0].set_title('Order Count per Month')
axes[0].set_ylabel('Orders')
axes[0].xaxis.set_major_locator(mdates.MonthLocator(interval=3))
axes[0].xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
axes[0].tick_params(axis='x', rotation=45)

axes[1].bar(monthly['Date'], monthly['Units_Sold'],
            color='#DD8452', alpha=0.8, width=20)
axes[1].set_title('Units Sold per Month')
axes[1].set_ylabel('Units')
axes[1].xaxis.set_major_locator(mdates.MonthLocator(interval=3))
axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
save('ts_04_monthly_orders.png')

# ─────────────────────────────────────────────────────────────
# PLOT 5 ─ Heatmap: Month vs Year (Revenue)
# ─────────────────────────────────────────────────────────────
print("[5/5] Seasonal Heatmap")

pivot = (df_dated.groupby(['Year','Month'])['Revenue']
                 .sum()
                 .unstack(level=0)
                 .reindex(index=range(1,13)))

pivot.index = month_labels

fig, ax = plt.subplots(figsize=(10, 7))
sns.heatmap(pivot / 1e5, annot=True, fmt='.1f', cmap='YlOrRd',
            linewidths=0.5, ax=ax,
            cbar_kws={'label': 'Revenue (₹ Lakhs)'})
ax.set_title('Seasonal Revenue Heatmap (Month × Year)',
             fontsize=14, fontweight='bold', pad=12)
ax.set_xlabel('Year')
ax.set_ylabel('Month')

plt.tight_layout()
save('ts_05_seasonal_heatmap.png')

# ─────────────────────────────────────────────────────────────
# Time Series Summary
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  TIME SERIES SUMMARY")
print("="*60)

yearly = df_dated.groupby('Year').agg(Revenue=('Revenue','sum'), Profit=('Profit','sum'))
print(f"\n  Year-wise Performance:")
print(f"  {'Year':<8} {'Revenue':>14} {'Profit':>14}")
print(f"  {'-'*36}")
for yr, row in yearly.iterrows():
    print(f"  {yr:<8} ₹{row['Revenue']:>12,.0f} ₹{row['Profit']:>12,.0f}")

best_month = monthly.loc[monthly['Revenue'].idxmax()]
worst_month = monthly.loc[monthly['Revenue'].idxmin()]
print(f"\n  Best Month  (Revenue) : {best_month['YearMonth']} — ₹{best_month['Revenue']:,.0f}")
print(f"  Worst Month (Revenue) : {worst_month['YearMonth']} — ₹{worst_month['Revenue']:,.0f}")
print(f"\n  Figures saved to: {FIG_DIR}")
print("="*60 + "\n")
