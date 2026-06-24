"""
=============================================================
  04_advanced_analysis.py
  Nike Sales Data Analysis — Step 4: Advanced Analysis
=============================================================
  Skills used : numpy, seaborn, pandas
  Input       : data/processed/nike_sales_cleaned.csv
  Output      : outputs/figures/adv_*.png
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
from scipy import stats  # for regression line

# ── Paths ─────────────────────────────────────────────────────
BASE    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN   = os.path.join(BASE, "data", "processed", "nike_sales_cleaned.csv")
FIG_DIR = os.path.join(BASE, "outputs", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ── Style ─────────────────────────────────────────────────────
sns.set_theme(style='darkgrid')
plt.rcParams.update({'figure.dpi': 150, 'axes.titlesize': 13,
                     'axes.labelsize': 11, 'xtick.labelsize': 9})
PALETTE = ['#4C72B0', '#DD8452', '#55A868', '#C44E52', '#8172B2']

def save(filename):
    path = os.path.join(FIG_DIR, filename)
    plt.savefig(path, bbox_inches='tight')
    plt.close()
    print(f"  ✓ Saved → {filename}")

# ─────────────────────────────────────────────────────────────
# Load Data
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 4 │ ADVANCED ANALYSIS")
print("="*60)

df = pd.read_csv(CLEAN, parse_dates=['Order_Date'])
print(f"  Loaded {len(df)} rows\n")

# Work only with rows where Revenue > 0 for margin analysis
df_rev = df[df['Revenue'] > 0].copy()

# ─────────────────────────────────────────────────────────────
# SECTION A ─ NumPy Statistical Summary
# ─────────────────────────────────────────────────────────────
print("="*60)
print("  SECTION A │ NUMPY STATISTICAL SUMMARY")
print("="*60)

numeric_cols = ['Units_Sold', 'MRP', 'Discount_Applied', 'Revenue', 'Profit']

for col in numeric_cols:
    data = df[col].dropna().values   # NumPy array
    print(f"\n  [{col}]")
    print(f"    Count      : {len(data):>10,}")
    print(f"    Mean       : {np.mean(data):>12.2f}")
    print(f"    Median     : {np.median(data):>12.2f}")
    print(f"    Std Dev    : {np.std(data):>12.2f}")
    print(f"    Min        : {np.min(data):>12.2f}")
    print(f"    Max        : {np.max(data):>12.2f}")
    print(f"    25th pctile: {np.percentile(data, 25):>12.2f}")
    print(f"    75th pctile: {np.percentile(data, 75):>12.2f}")
    print(f"    Skewness   : {stats.skew(data):>12.3f}")

# ─────────────────────────────────────────────────────────────
# PLOT 1 ─ Correlation Heatmap
# ─────────────────────────────────────────────────────────────
print("\n[1/6] Correlation Heatmap")

corr_cols   = ['Units_Sold', 'MRP', 'Discount_Applied', 'Revenue', 'Profit', 'Profit_Margin_Pct']
corr_matrix = df[corr_cols].corr()   # pandas uses numpy under the hood

mask = np.triu(np.ones_like(corr_matrix, dtype=bool))  # upper triangle mask (numpy!)

fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f',
            cmap='RdYlGn', center=0,
            square=True, linewidths=0.5,
            cbar_kws={'shrink': 0.8}, ax=ax)

ax.set_title('Correlation Matrix (Key Numeric Variables)',
             fontsize=14, fontweight='bold', pad=12)

# ── Insight annotation
top_corr = corr_matrix.unstack().drop_duplicates()
top_corr = top_corr[top_corr.index.get_level_values(0) != top_corr.index.get_level_values(1)]
top_corr = top_corr.abs().sort_values(ascending=False)

plt.tight_layout()
save('adv_01_correlation_heatmap.png')

print(f"\n  Top 5 Correlations:")
shown = set()
count = 0
for (a, b), val in top_corr.items():
    pair = frozenset([a, b])
    if pair not in shown:
        shown.add(pair)
        print(f"    {a:22} ↔ {b:22} : {corr_matrix.loc[a,b]:+.3f}")
        count += 1
        if count == 5:
            break

# ─────────────────────────────────────────────────────────────
# PLOT 2 ─ Discount vs Revenue Scatter
# ─────────────────────────────────────────────────────────────
print("\n[2/6] Discount vs Revenue (Does discount drive revenue?)")

df_disc = df[(df['Discount_Applied'] > 0) & (df['Revenue'] > 0)].copy()

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Impact of Discount on Revenue & Profit',
             fontsize=14, fontweight='bold')

# Scatter + regression line
sns.regplot(data=df_disc, x='Discount_Applied', y='Revenue',
            scatter_kws={'alpha': 0.3, 's': 20, 'color': '#4C72B0'},
            line_kws={'color': '#C44E52', 'lw': 2},
            ax=axes[0])
axes[0].set_title('Discount vs Revenue')
axes[0].set_xlabel('Discount Applied')
axes[0].set_ylabel('Revenue (₹)')

# Correlation coefficient (numpy)
r, p = stats.pearsonr(df_disc['Discount_Applied'], df_disc['Revenue'])
axes[0].text(0.05, 0.92, f'r = {r:.3f}  (p={p:.4f})',
             transform=axes[0].transAxes,
             bbox=dict(facecolor='white', alpha=0.8), fontsize=9)

# Discount vs Profit
sns.regplot(data=df_disc, x='Discount_Applied', y='Profit',
            scatter_kws={'alpha': 0.3, 's': 20, 'color': '#8172B2'},
            line_kws={'color': '#DD8452', 'lw': 2},
            ax=axes[1])
axes[1].set_title('Discount vs Profit')
axes[1].set_xlabel('Discount Applied')
axes[1].set_ylabel('Profit (₹)')
axes[1].axhline(0, color='black', lw=0.7, ls='--')

r2, p2 = stats.pearsonr(df_disc['Discount_Applied'], df_disc['Profit'])
axes[1].text(0.05, 0.92, f'r = {r2:.3f}  (p={p2:.4f})',
             transform=axes[1].transAxes,
             bbox=dict(facecolor='white', alpha=0.8), fontsize=9)

plt.tight_layout()
save('adv_02_discount_impact.png')

print(f"  Discount ↔ Revenue correlation : r = {r:.3f}")
print(f"  Discount ↔ Profit  correlation : r = {r2:.3f}")

# ─────────────────────────────────────────────────────────────
# PLOT 3 ─ MRP vs Profit Margin
# ─────────────────────────────────────────────────────────────
print("\n[3/6] MRP vs Profit Margin")

df_margin = df_rev.dropna(subset=['Profit_Margin_Pct']).copy()

fig, ax = plt.subplots(figsize=(10, 6))
scatter = ax.scatter(df_margin['MRP'], df_margin['Profit_Margin_Pct'],
                     c=df_margin['Profit_Margin_Pct'],
                     cmap='RdYlGn', alpha=0.5, s=20,
                     vmin=-200, vmax=200)

# Regression line (numpy polyfit)
x = df_margin['MRP'].values
y = df_margin['Profit_Margin_Pct'].values
m, b  = np.polyfit(x, y, 1)           # degree 1 polynomial = straight line
x_line = np.linspace(x.min(), x.max(), 200)
ax.plot(x_line, m * x_line + b, color='#C44E52', lw=2.5, label=f'Trend (slope={m:.4f})')

ax.axhline(0, color='black', lw=0.8, ls='--')
ax.set_title('MRP vs Profit Margin %', fontsize=14, fontweight='bold')
ax.set_xlabel('MRP (₹)')
ax.set_ylabel('Profit Margin (%)')
ax.legend()
plt.colorbar(scatter, ax=ax, label='Profit Margin %')

plt.tight_layout()
save('adv_03_mrp_vs_margin.png')

print(f"  Trend slope : {m:.5f} (margin change per ₹1 MRP increase)")

# ─────────────────────────────────────────────────────────────
# PLOT 4 ─ Online vs Retail — Deep Dive
# ─────────────────────────────────────────────────────────────
print("\n[4/6] Online vs Retail Deep Dive")

channel_pl = (df.groupby(['Sales_Channel', 'Product_Line'])
                .agg(Revenue=('Revenue', 'sum'),
                     Profit =('Profit',  'sum'),
                     Avg_Margin=('Profit_Margin_Pct','mean'))
                .reset_index())

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Online vs Retail: Revenue & Profit by Product Line',
             fontsize=14, fontweight='bold')

# Grouped bar
x     = np.arange(len(channel_pl['Product_Line'].unique()))
pl_names = sorted(channel_pl['Product_Line'].unique())
online = channel_pl[channel_pl['Sales_Channel'] == 'Online'].set_index('Product_Line')
retail = channel_pl[channel_pl['Sales_Channel'] == 'Retail'].set_index('Product_Line')
online = online.reindex(pl_names).fillna(0)
retail = retail.reindex(pl_names).fillna(0)

width = 0.35
bars1 = axes[0].bar(x - width/2, online['Revenue'], width,
                    label='Online',  color='#4C72B0', alpha=0.9)
bars2 = axes[0].bar(x + width/2, retail['Revenue'], width,
                    label='Retail',  color='#DD8452', alpha=0.9)
axes[0].set_xticks(x)
axes[0].set_xticklabels(pl_names, rotation=20, ha='right')
axes[0].set_title('Revenue: Online vs Retail')
axes[0].set_ylabel('Revenue (₹)')
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[0].legend()

# Profit grouped bar
axes[1].bar(x - width/2, online['Profit'], width, label='Online',  color='#4C72B0', alpha=0.9)
axes[1].bar(x + width/2, retail['Profit'], width, label='Retail',  color='#DD8452', alpha=0.9)
axes[1].set_xticks(x)
axes[1].set_xticklabels(pl_names, rotation=20, ha='right')
axes[1].set_title('Profit: Online vs Retail')
axes[1].set_ylabel('Profit (₹)')
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[1].axhline(0, color='black', lw=0.7)
axes[1].legend()

plt.tight_layout()
save('adv_04_channel_deep_dive.png')

# Channel stats
ch_stats = df.groupby('Sales_Channel').agg(
    Avg_Profit=('Profit','mean'),
    Avg_Revenue=('Revenue','mean'),
    Avg_Margin=('Profit_Margin_Pct','mean')
)
print(f"\n  Channel Statistics:")
print(ch_stats.to_string())

# ─────────────────────────────────────────────────────────────
# PLOT 5 ─ Pair Plot (NumPy-powered relationships)
# ─────────────────────────────────────────────────────────────
print("\n[5/6] Pair Plot — Key Variables")

df_pair = df[['MRP','Revenue','Profit','Discount_Applied','Gender_Category']].dropna()
# Sample for speed (pair plot is expensive on 2500 rows)
df_pair_sample = df_pair.sample(min(800, len(df_pair)), random_state=42)

g = sns.pairplot(df_pair_sample, hue='Gender_Category',
                 vars=['MRP','Revenue','Profit','Discount_Applied'],
                 plot_kws={'alpha': 0.4, 's': 15},
                 palette={'Men': '#4C72B0', 'Women': '#DD8452', 'Kids': '#55A868'},
                 diag_kind='kde', corner=True)
g.figure.suptitle('Pair Plot: Key Numeric Variables by Gender',
                  fontsize=13, fontweight='bold', y=1.02)

save('adv_05_pair_plot.png')

# ─────────────────────────────────────────────────────────────
# PLOT 6 ─ Profit Margin Distribution by Product Line
# ─────────────────────────────────────────────────────────────
print("[6/6] Profit Margin by Product Line")

df_margin_pl = df_margin[df_margin['Profit_Margin_Pct'].between(-500, 500)]

fig, ax = plt.subplots(figsize=(12, 6))
sns.boxplot(data=df_margin_pl, x='Product_Line', y='Profit_Margin_Pct',
            palette=PALETTE, ax=ax)
ax.axhline(0, color='red', lw=1.5, ls='--', label='Break-even (0%)')
ax.set_title('Profit Margin % Distribution by Product Line',
             fontsize=14, fontweight='bold')
ax.set_xlabel('Product Line')
ax.set_ylabel('Profit Margin (%)')
ax.legend()
plt.tight_layout()
save('adv_06_margin_by_product.png')

# NumPy: margin quartiles per product line
print(f"\n  Profit Margin Percentiles by Product Line:")
print(f"  {'Product Line':<18} {'P25':>8} {'Median':>8} {'P75':>8} {'Mean':>8}")
print(f"  {'-'*46}")
for pl in sorted(df_margin_pl['Product_Line'].unique()):
    data = df_margin_pl[df_margin_pl['Product_Line']==pl]['Profit_Margin_Pct'].values
    print(f"  {pl:<18} {np.percentile(data,25):>7.1f}% {np.median(data):>7.1f}% "
          f"{np.percentile(data,75):>7.1f}% {np.mean(data):>7.1f}%")

print(f"\n  All figures saved to: {FIG_DIR}")
print("\n" + "="*60)
print("  ADVANCED ANALYSIS COMPLETE")
print("="*60 + "\n")
