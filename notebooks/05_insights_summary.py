"""
=============================================================
  05_insights_summary.py
  Nike Sales Data Analysis — Step 5: Final Insights & Report
=============================================================
  Skills used : pandas (final aggregations), file writing
  Input       : data/processed/nike_sales_cleaned.csv
  Output      : outputs/reports/summary_report.md
               outputs/figures/insights_*.png
=============================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ── Paths ─────────────────────────────────────────────────────
BASE       = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN      = os.path.join(BASE, "data", "processed", "nike_sales_cleaned.csv")
FIG_DIR    = os.path.join(BASE, "outputs", "figures")
REPORT_DIR = os.path.join(BASE, "outputs", "reports")
os.makedirs(FIG_DIR,    exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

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
print("  STEP 5 │ INSIGHTS & SUMMARY REPORT")
print("="*60)

df = pd.read_csv(CLEAN, parse_dates=['Order_Date'])
print(f"  Loaded {len(df)} rows\n")

# ─────────────────────────────────────────────────────────────
# SECTION A ─ KPI Dashboard (Key Performance Indicators)
# ─────────────────────────────────────────────────────────────
print("="*60)
print("  KEY PERFORMANCE INDICATORS (KPIs)")
print("="*60)

total_revenue       = df['Revenue'].sum()
total_profit        = df['Profit'].sum()
total_orders        = len(df)
total_units         = df['Units_Sold'].sum()
total_returns       = df['Is_Return'].sum()
avg_mrp             = df['MRP'].mean()
avg_discount        = df['Discount_Applied'].mean()
orders_with_disc    = (df['Discount_Applied'] > 0).sum()
pct_orders_disc     = orders_with_disc / total_orders * 100
zero_rev_orders     = df['Zero_Revenue_Flag'].sum()
profitable_orders   = (df['Profit'] > 0).sum()
loss_orders         = (df['Profit'] < 0).sum()
pct_profitable      = profitable_orders / total_orders * 100

best_region         = df.groupby('Region')['Revenue'].sum().idxmax()
best_product_line   = df.groupby('Product_Line')['Revenue'].sum().idxmax()
best_product        = df.groupby('Product_Name')['Revenue'].sum().idxmax()
best_channel        = df.groupby('Sales_Channel')['Revenue'].sum().idxmax()
best_gender         = df.groupby('Gender_Category')['Revenue'].sum().idxmax()

kpis = {
    "Total Revenue"              : f"₹{total_revenue:,.2f}",
    "Total Profit"               : f"₹{total_profit:,.2f}",
    "Total Orders"               : f"{total_orders:,}",
    "Total Units Sold"           : f"{total_units:,.0f}",
    "Total Return Orders"        : f"{total_returns:,}",
    "Average MRP"                : f"₹{avg_mrp:,.2f}",
    "Average Discount"           : f"{avg_discount:.3f}",
    "Orders with Discount"       : f"{orders_with_disc:,} ({pct_orders_disc:.1f}%)",
    "Zero-Revenue Orders"        : f"{zero_rev_orders:,}",
    "Profitable Orders"          : f"{profitable_orders:,} ({pct_profitable:.1f}%)",
    "Loss-Making Orders"         : f"{loss_orders:,} ({100-pct_profitable:.1f}%)",
    "Best Region (Revenue)"      : best_region,
    "Best Product Line (Revenue)": best_product_line,
    "Best Product (Revenue)"     : best_product,
    "Best Channel (Revenue)"     : best_channel,
    "Best Gender Category"       : best_gender,
}

for k, v in kpis.items():
    print(f"  {k:<32} : {v}")

# ─────────────────────────────────────────────────────────────
# PLOT 1 ─ KPI Dashboard Visual
# ─────────────────────────────────────────────────────────────
print("\n[1/3] KPI Dashboard Plot")

fig = plt.figure(figsize=(14, 8))
fig.patch.set_facecolor('#1a1a2e')

ax_title = fig.add_axes([0, 0.88, 1, 0.12])
ax_title.set_facecolor('#16213e')
ax_title.text(0.5, 0.5, '🏃 Nike Sales — KPI Dashboard',
              ha='center', va='center', fontsize=20,
              color='white', fontweight='bold')
ax_title.axis('off')

kpi_boxes = [
    ("Total Revenue",   f"₹{total_revenue/1e6:.2f}M", '#4C72B0'),
    ("Total Profit",    f"₹{total_profit/1e6:.2f}M",  '#55A868' if total_profit >= 0 else '#C44E52'),
    ("Total Orders",    f"{total_orders:,}",           '#DD8452'),
    ("Units Sold",      f"{total_units:,.0f}",         '#8172B2'),
    ("Avg MRP",         f"₹{avg_mrp:,.0f}",            '#937860'),
    ("% Profitable",    f"{pct_profitable:.1f}%",      '#DA8BC3'),
]

for i, (label, value, color) in enumerate(kpi_boxes):
    row = i // 3
    col = i %  3
    left   = 0.02 + col * 0.33
    bottom = 0.44  - row * 0.44
    ax = fig.add_axes([left, bottom, 0.30, 0.40])
    ax.set_facecolor(color)
    ax.text(0.5, 0.62, value,  ha='center', va='center',
            fontsize=22, fontweight='bold', color='white',
            transform=ax.transAxes)
    ax.text(0.5, 0.25, label,  ha='center', va='center',
            fontsize=11, color='white', alpha=0.85,
            transform=ax.transAxes)
    ax.axis('off')

save('insights_01_kpi_dashboard.png')

# ─────────────────────────────────────────────────────────────
# SECTION B ─ Hypothetical Scenarios ("What if?")
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  WHAT-IF ANALYSIS")
print("="*60)

# Scenario 1: Remove all return orders
no_returns      = df[df['Is_Return'] == False]
profit_no_ret   = no_returns['Profit'].sum()
revenue_no_ret  = no_returns['Revenue'].sum()
print(f"\n  [Scenario 1] Remove all return orders ({total_returns:,} removed):")
print(f"    Revenue : ₹{revenue_no_ret:,.0f}  (was ₹{total_revenue:,.0f})")
print(f"    Profit  : ₹{profit_no_ret:,.0f}  (was ₹{total_profit:,.0f})")
print(f"    Profit delta : ₹{profit_no_ret - total_profit:+,.0f}")

# Scenario 2: Remove all zero-revenue orders
no_zero_rev   = df[df['Revenue'] > 0]
profit_no_zero  = no_zero_rev['Profit'].sum()
print(f"\n  [Scenario 2] Exclude zero-revenue orders ({zero_rev_orders:,} removed):")
print(f"    Orders remaining : {len(no_zero_rev):,}")
print(f"    Profit  : ₹{profit_no_zero:,.0f}  (was ₹{total_profit:,.0f})")

# Scenario 3: What if discounts were capped at 0.5?
df_capped      = df.copy()
df_capped_rev  = np.where(df['Discount_Applied'] > 0.5, df['Revenue'] * 1.1, df['Revenue'])
high_disc_rows = (df['Discount_Applied'] > 0.5).sum()
print(f"\n  [Scenario 3] Cap all discounts at 50% (crude estimate):")
print(f"    Orders with disc > 50%  : {high_disc_rows:,}")
print(f"    Estimated revenue boost : ₹{(df_capped_rev.sum() - total_revenue):+,.0f}")

# ─────────────────────────────────────────────────────────────
# PLOT 2 ─ ROI / Efficiency by Product Line
# ─────────────────────────────────────────────────────────────
print("\n[2/3] ROI Chart")

roi = (df.groupby('Product_Line')
         .agg(Revenue=('Revenue','sum'), Profit=('Profit','sum'))
         .reset_index())
roi['ROI_Pct'] = np.where(roi['Revenue'] > 0,
                           (roi['Profit'] / roi['Revenue']) * 100,
                           np.nan)
roi = roi.sort_values('ROI_Pct', ascending=True)

fig, ax = plt.subplots(figsize=(10, 5))
colors = ['#55A868' if v >= 0 else '#C44E52' for v in roi['ROI_Pct']]
bars = ax.barh(roi['Product_Line'], roi['ROI_Pct'], color=colors)
ax.axvline(0, color='black', lw=0.8)
ax.set_title('Return on Investment (%) by Product Line\n(Profit / Revenue × 100)',
             fontsize=13, fontweight='bold')
ax.set_xlabel('ROI %')

for bar, val in zip(bars, roi['ROI_Pct']):
    xpos = bar.get_width() + (1 if val >= 0 else -1)
    ax.text(xpos, bar.get_y() + bar.get_height()/2,
            f'{val:+.1f}%', va='center', fontsize=10, fontweight='bold',
            color='#333333')

plt.tight_layout()
save('insights_02_roi_by_product.png')

print(f"\n  ROI by Product Line:")
for _, row in roi.sort_values('ROI_Pct', ascending=False).iterrows():
    bar = "▓" * int(abs(row['ROI_Pct']) / 2)
    sign = "+" if row['ROI_Pct'] >= 0 else "-"
    print(f"    {row['Product_Line']:<18} {sign}{abs(row['ROI_Pct']):.1f}%  {bar}")

# ─────────────────────────────────────────────────────────────
# PLOT 3 ─ Final Summary: Revenue Flow Sankey-style Bar
# ─────────────────────────────────────────────────────────────
print("\n[3/3] Revenue Breakdown Summary")

breakdown = {
    'Total Orders'        : total_orders,
    'With Revenue > 0'    : (df['Revenue'] > 0).sum(),
    'Profitable Orders'   : profitable_orders,
    'Returns'             : total_returns,
    'Loss-making Orders'  : loss_orders,
}

fig, ax = plt.subplots(figsize=(10, 5))
x_labels = list(breakdown.keys())
values   = list(breakdown.values())
bar_colors = ['#4C72B0', '#5588CC', '#55A868', '#C44E52', '#DD8452']
bars = ax.bar(x_labels, values, color=bar_colors, edgecolor='white', lw=1.5)

for bar, val in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8,
            f'{val:,}', ha='center', fontsize=10, fontweight='bold')

ax.set_title('Order Breakdown Summary', fontsize=14, fontweight='bold')
ax.set_ylabel('Number of Orders')
ax.tick_params(axis='x', rotation=15)
plt.tight_layout()
save('insights_03_order_breakdown.png')

# ─────────────────────────────────────────────────────────────
# SECTION C ─ Business Recommendations
# ─────────────────────────────────────────────────────────────
recommendations = []

# Auto-generate based on actual data
best_pl_roi = roi.sort_values('ROI_Pct', ascending=False).iloc[0]
worst_pl_roi = roi.sort_values('ROI_Pct').iloc[0]

ret_by_pl = df[df['Is_Return']].groupby('Product_Line')['Is_Return'].count().sort_values(ascending=False)
highest_ret_pl = ret_by_pl.index[0] if len(ret_by_pl) > 0 else "N/A"

channel_profit = df.groupby('Sales_Channel')['Profit'].mean().sort_values(ascending=False)
best_ch = channel_profit.index[0] if len(channel_profit) > 0 else "N/A"

recommendations = [
    f"Focus marketing investment on **{best_pl_roi['Product_Line']}** — it has the highest ROI ({best_pl_roi['ROI_Pct']:+.1f}%).",
    f"Investigate **{worst_pl_roi['Product_Line']}** category which shows the lowest ROI ({worst_pl_roi['ROI_Pct']:+.1f}%).",
    f"**{best_region}** generates the most revenue — consider increasing inventory there.",
    f"**{highest_ret_pl}** has the most return orders — investigate quality / sizing issues.",
    f"**{best_ch}** channel is more profitable on average — consider shifting ad spend accordingly.",
    f"{pct_orders_disc:.0f}% of orders have a discount applied — evaluate if discounts are eroding margin.",
    f"{zero_rev_orders:,} orders have zero revenue recorded — data pipeline fix needed to capture these sales.",
]

print("\n" + "="*60)
print("  BUSINESS RECOMMENDATIONS")
print("="*60)
for i, rec in enumerate(recommendations, 1):
    print(f"\n  {i}. {rec}")

# ─────────────────────────────────────────────────────────────
# Save Markdown Report
# ─────────────────────────────────────────────────────────────
report_path = os.path.join(REPORT_DIR, "summary_report.md")

lines = [
    "# Nike Sales Data Analysis — Summary Report",
    "",
    "## Key Performance Indicators",
    "",
    "| Metric | Value |",
    "|--------|-------|",
]
for k, v in kpis.items():
    lines.append(f"| {k} | {v} |")

lines += [
    "",
    "## What-If Scenarios",
    "",
    f"| Scenario | Impact |",
    f"|----------|--------|",
    f"| Remove all returns ({total_returns} orders) | Profit changes by ₹{profit_no_ret - total_profit:+,.0f} |",
    f"| Exclude zero-revenue orders ({zero_rev_orders}) | Remaining profit: ₹{profit_no_zero:,.0f} |",
    f"| Cap discounts at 50% | Estimated revenue boost: ₹{df_capped_rev.sum() - total_revenue:+,.0f} |",
    "",
    "## Business Recommendations",
    "",
]
for i, rec in enumerate(recommendations, 1):
    lines.append(f"{i}. {rec}")

lines += [
    "",
    "## ROI by Product Line",
    "",
    "| Product Line | ROI % |",
    "|---|---|",
]
for _, row in roi.sort_values('ROI_Pct', ascending=False).iterrows():
    lines.append(f"| {row['Product_Line']} | {row['ROI_Pct']:+.2f}% |")

lines += ["", "---", "*Report auto-generated by 05_insights_summary.py*"]

with open(report_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print(f"\n  ✓ Report saved to:\n    {report_path}")
print("\n" + "="*60)
print("  INSIGHTS & SUMMARY COMPLETE")
print("="*60 + "\n")
