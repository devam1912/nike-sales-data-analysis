"""
=============================================================
  02_eda.py
  Nike Sales Data Analysis — Step 2: Exploratory Data Analysis
=============================================================
  Skills used : pandas, matplotlib, seaborn
  Input       : data/processed/nike_sales_cleaned.csv
  Output      : outputs/figures/eda_*.png
=============================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')   # non-interactive backend (no pop-up window needed)
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ── Paths ────────────────────────────────────────────────────
BASE    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN   = os.path.join(BASE, "data", "processed", "nike_sales_cleaned.csv")
FIG_DIR = os.path.join(BASE, "outputs", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ── Global Plot Style ─────────────────────────────────────────
sns.set_theme(style='darkgrid', palette='muted')
PALETTE = ['#4C72B0', '#DD8452', '#55A868', '#C44E52',
           '#8172B2', '#937860', '#DA8BC3', '#8C8C8C']
plt.rcParams.update({
    'figure.dpi'      : 150,
    'font.family'     : 'DejaVu Sans',
    'axes.titlesize'  : 13,
    'axes.labelsize'  : 11,
    'xtick.labelsize' : 9,
    'ytick.labelsize' : 9,
})

def save(filename):
    path = os.path.join(FIG_DIR, filename)
    plt.savefig(path, bbox_inches='tight')
    plt.close()
    print(f"  ✓ Saved → {filename}")

# ─────────────────────────────────────────────────────────────
# Load Data
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 2 │ EXPLORATORY DATA ANALYSIS (EDA)")
print("="*60)

df = pd.read_csv(CLEAN, parse_dates=['Order_Date'])
print(f"  Loaded {len(df)} rows × {len(df.columns)} columns\n")

# ─────────────────────────────────────────────────────────────
# PLOT 1 ─ Profit Distribution
# ─────────────────────────────────────────────────────────────
print("[1/9] Profit Distribution")
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Profit Distribution', fontsize=15, fontweight='bold')

# Histogram + KDE
sns.histplot(df['Profit'], kde=True, color='#4C72B0',
             bins=50, ax=axes[0])
axes[0].axvline(df['Profit'].mean(),   color='red',    ls='--', lw=1.5, label=f"Mean  ₹{df['Profit'].mean():,.0f}")
axes[0].axvline(df['Profit'].median(), color='orange', ls='--', lw=1.5, label=f"Median ₹{df['Profit'].median():,.0f}")
axes[0].set_title('Histogram + KDE')
axes[0].set_xlabel('Profit (₹)')
axes[0].legend()

# Box plot — profit by gender category
sns.boxplot(data=df, x='Gender_Category', y='Profit',
            palette=PALETTE[:3], ax=axes[1])
axes[1].set_title('Profit by Gender Category')
axes[1].set_xlabel('')
axes[1].set_ylabel('Profit (₹)')

plt.tight_layout()
save('eda_01_profit_distribution.png')

# ─────────────────────────────────────────────────────────────
# PLOT 2 ─ Revenue & Profit by Product Line
# ─────────────────────────────────────────────────────────────
print("[2/9] Revenue & Profit by Product Line")

pl_agg = (df.groupby('Product_Line')
            .agg(Total_Revenue=('Revenue',   'sum'),
                 Total_Profit =('Profit',    'sum'),
                 Avg_Profit   =('Profit',    'mean'))
            .sort_values('Total_Revenue', ascending=False)
            .reset_index())

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Performance by Product Line', fontsize=15, fontweight='bold')

# Revenue bar chart
bars1 = axes[0].barh(pl_agg['Product_Line'], pl_agg['Total_Revenue'],
                     color=PALETTE[:len(pl_agg)])
axes[0].set_title('Total Revenue')
axes[0].set_xlabel('Revenue (₹)')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
for bar in bars1:
    width = bar.get_width()
    axes[0].text(width * 1.01, bar.get_y() + bar.get_height()/2,
                 f'₹{width/1e6:.1f}M', va='center', fontsize=8)

# Profit bar chart (colored green/red)
colors_profit = ['#55A868' if v >= 0 else '#C44E52' for v in pl_agg['Total_Profit']]
bars2 = axes[1].barh(pl_agg['Product_Line'], pl_agg['Total_Profit'], color=colors_profit)
axes[1].set_title('Total Profit')
axes[1].set_xlabel('Profit (₹)')
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[1].axvline(0, color='black', lw=0.8)

plt.tight_layout()
save('eda_02_by_product_line.png')

# Print the numbers
print(f"\n  {'Product Line':<18} {'Revenue':>12} {'Profit':>12} {'Avg Profit':>12}")
print(f"  {'-'*54}")
for _, row in pl_agg.iterrows():
    print(f"  {row['Product_Line']:<18} ₹{row['Total_Revenue']:>10,.0f} ₹{row['Total_Profit']:>10,.0f} ₹{row['Avg_Profit']:>10,.0f}")

# ─────────────────────────────────────────────────────────────
# PLOT 3 ─ Revenue & Profit by Region
# ─────────────────────────────────────────────────────────────
print("\n[3/9] Revenue & Profit by Region")

region_agg = (df.groupby('Region')
                .agg(Total_Revenue=('Revenue', 'sum'),
                     Total_Profit =('Profit',  'sum'))
                .sort_values('Total_Revenue', ascending=False)
                .reset_index())

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Performance by Region', fontsize=15, fontweight='bold')

bars = axes[0].bar(region_agg['Region'], region_agg['Total_Revenue'],
                   color=sns.color_palette('Blues_d', len(region_agg)))
axes[0].set_title('Total Revenue by City')
axes[0].set_ylabel('Revenue (₹)')
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[0].tick_params(axis='x', rotation=30)

colors_r = ['#55A868' if v >= 0 else '#C44E52' for v in region_agg['Total_Profit']]
axes[1].bar(region_agg['Region'], region_agg['Total_Profit'], color=colors_r)
axes[1].set_title('Total Profit by City')
axes[1].set_ylabel('Profit (₹)')
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[1].tick_params(axis='x', rotation=30)
axes[1].axhline(0, color='black', lw=0.8)

plt.tight_layout()
save('eda_03_by_region.png')

# ─────────────────────────────────────────────────────────────
# PLOT 4 ─ Sales Channel Comparison
# ─────────────────────────────────────────────────────────────
print("[4/9] Sales Channel Comparison")

ch_agg = (df.groupby('Sales_Channel')
            .agg(Total_Revenue=('Revenue', 'sum'),
                 Total_Profit =('Profit',  'sum'),
                 Order_Count  =('Order_ID','count'))
            .reset_index())

fig, axes = plt.subplots(1, 3, figsize=(14, 5))
fig.suptitle('Online vs Retail Channel Analysis', fontsize=15, fontweight='bold')

# Pie — order count
axes[0].pie(ch_agg['Order_Count'], labels=ch_agg['Sales_Channel'],
            autopct='%1.1f%%', colors=['#4C72B0','#DD8452'],
            startangle=90, textprops={'fontsize': 11})
axes[0].set_title('Order Count Split')

# Bar — revenue
axes[1].bar(ch_agg['Sales_Channel'], ch_agg['Total_Revenue'],
            color=['#4C72B0','#DD8452'])
axes[1].set_title('Total Revenue')
axes[1].set_ylabel('Revenue (₹)')
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
for i, row in ch_agg.iterrows():
    axes[1].text(i, row['Total_Revenue'] * 1.01,
                 f'₹{row["Total_Revenue"]/1e6:.1f}M', ha='center', fontsize=9)

# Bar — profit
axes[2].bar(ch_agg['Sales_Channel'], ch_agg['Total_Profit'],
            color=['#55A868','#C44E52'])
axes[2].set_title('Total Profit')
axes[2].set_ylabel('Profit (₹)')
axes[2].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))

plt.tight_layout()
save('eda_04_sales_channel.png')

# ─────────────────────────────────────────────────────────────
# PLOT 5 ─ Units Sold by Gender Category
# ─────────────────────────────────────────────────────────────
print("[5/9] Units Sold by Gender Category")

gender_agg = (df.groupby('Gender_Category')
                .agg(Total_Units=('Units_Sold','sum'),
                     Total_Revenue=('Revenue','sum'))
                .reset_index()
                .sort_values('Total_Units', ascending=False))

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Performance by Gender Category', fontsize=15, fontweight='bold')

sns.barplot(data=gender_agg, x='Gender_Category', y='Total_Units',
            palette=PALETTE[:3], ax=axes[0])
axes[0].set_title('Total Units Sold')
axes[0].set_ylabel('Units')
axes[0].set_xlabel('')

# Stacked bar — product line within gender
gender_pl = (df.groupby(['Gender_Category', 'Product_Line'])['Revenue']
               .sum().unstack(fill_value=0))
gender_pl.plot(kind='bar', stacked=True, colormap='Set2',
               ax=axes[1], width=0.6)
axes[1].set_title('Revenue by Gender × Product Line')
axes[1].set_ylabel('Revenue (₹)')
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[1].tick_params(axis='x', rotation=15)
axes[1].legend(fontsize=8, loc='upper right')

plt.tight_layout()
save('eda_05_gender_category.png')

# ─────────────────────────────────────────────────────────────
# PLOT 6 ─ Top 10 Products by Revenue
# ─────────────────────────────────────────────────────────────
print("[6/9] Top 10 Products by Revenue")

top10_rev = (df.groupby('Product_Name')
               .agg(Total_Revenue=('Revenue',   'sum'),
                    Total_Units  =('Units_Sold','sum'))
               .sort_values('Total_Revenue', ascending=False)
               .head(10)
               .reset_index())

top10_profit = (df.groupby('Product_Name')['Profit']
                  .sum()
                  .sort_values(ascending=False)
                  .head(10)
                  .reset_index())

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Top 10 Products', fontsize=15, fontweight='bold')

# By Revenue
bars = axes[0].barh(top10_rev['Product_Name'], top10_rev['Total_Revenue'],
                    color=sns.color_palette('RdYlGn', 10)[::-1])
axes[0].set_title('Top 10 by Revenue')
axes[0].set_xlabel('Revenue (₹)')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[0].invert_yaxis()   # highest at top

# By Profit
colors_p = ['#55A868' if v >= 0 else '#C44E52' for v in top10_profit['Profit']]
axes[1].barh(top10_profit['Product_Name'], top10_profit['Profit'], color=colors_p)
axes[1].set_title('Top 10 by Profit')
axes[1].set_xlabel('Profit (₹)')
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
axes[1].invert_yaxis()
axes[1].axvline(0, color='black', lw=0.8)

plt.tight_layout()
save('eda_06_top10_products.png')

# ─────────────────────────────────────────────────────────────
# PLOT 7 ─ MRP Distribution by Product Line
# ─────────────────────────────────────────────────────────────
print("[7/9] MRP Distribution by Product Line")

fig, ax = plt.subplots(figsize=(12, 6))
sns.violinplot(data=df, x='Product_Line', y='MRP',
               palette=PALETTE, inner='quartile', ax=ax)
ax.set_title('MRP Distribution by Product Line', fontsize=14, fontweight='bold')
ax.set_xlabel('Product Line')
ax.set_ylabel('MRP (₹)')
ax.tick_params(axis='x', rotation=20)
plt.tight_layout()
save('eda_07_mrp_distribution.png')

# ─────────────────────────────────────────────────────────────
# PLOT 8 ─ Returns Analysis (Is_Return flag)
# ─────────────────────────────────────────────────────────────
print("[8/9] Returns Analysis")

returns_by_product = (df[df['Is_Return'] == True]
                        .groupby('Product_Line')['Is_Return']
                        .count()
                        .sort_values(ascending=False)
                        .reset_index()
                        .rename(columns={'Is_Return': 'Return_Count'}))

returns_by_region  = (df[df['Is_Return'] == True]
                        .groupby('Region')['Is_Return']
                        .count()
                        .sort_values(ascending=False)
                        .reset_index()
                        .rename(columns={'Is_Return': 'Return_Count'}))

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Returns Analysis', fontsize=15, fontweight='bold')

axes[0].bar(returns_by_product['Product_Line'],
            returns_by_product['Return_Count'],
            color='#C44E52')
axes[0].set_title('Returns by Product Line')
axes[0].set_ylabel('Return Count')
axes[0].tick_params(axis='x', rotation=20)

axes[1].bar(returns_by_region['Region'],
            returns_by_region['Return_Count'],
            color='#DD8452')
axes[1].set_title('Returns by Region')
axes[1].set_ylabel('Return Count')
axes[1].tick_params(axis='x', rotation=30)

plt.tight_layout()
save('eda_08_returns.png')

# ─────────────────────────────────────────────────────────────
# PLOT 9 ─ Discount Distribution
# ─────────────────────────────────────────────────────────────
print("[9/9] Discount Distribution")

disc_nonzero = df[df['Discount_Applied'] > 0]

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Discount Analysis', fontsize=15, fontweight='bold')

sns.histplot(disc_nonzero['Discount_Applied'], kde=True,
             bins=30, color='#8172B2', ax=axes[0])
axes[0].set_title(f'Discount Distribution\n(only orders with discounts, n={len(disc_nonzero)})')
axes[0].set_xlabel('Discount Applied')

avg_disc = (df.groupby('Product_Line')['Discount_Applied']
              .mean()
              .sort_values(ascending=False))
axes[1].bar(avg_disc.index, avg_disc.values,
            color=sns.color_palette('coolwarm', len(avg_disc)))
axes[1].set_title('Avg Discount by Product Line')
axes[1].set_ylabel('Avg Discount')
axes[1].tick_params(axis='x', rotation=20)

plt.tight_layout()
save('eda_09_discount.png')

# ─────────────────────────────────────────────────────────────
# Print EDA Summary
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  EDA SUMMARY")
print("="*60)
print(f"  Total Revenue  : ₹{df['Revenue'].sum():>12,.2f}")
print(f"  Total Profit   : ₹{df['Profit'].sum():>12,.2f}")
print(f"  Avg MRP        : ₹{df['MRP'].mean():>12,.2f}")
print(f"  Total Returns  :  {df['Is_Return'].sum():>12,}")
print(f"  Orders w/ Disc :  {(df['Discount_Applied']>0).sum():>12,}")
print(f"\n  Best Region (Revenue)  : {region_agg.iloc[0]['Region']}")
print(f"  Best Product (Revenue) : {top10_rev.iloc[0]['Product_Name']}")
print(f"\n  All figures saved to: {FIG_DIR}")
print("="*60 + "\n")
