"""
=============================================================
  01_data_cleaning.py
  Nike Sales Data Analysis — Step 1: Data Cleaning
=============================================================
  Skills used : pandas, numpy
  Input       : data/raw/Nike_Sales_Uncleaned.csv
  Output      : data/processed/nike_sales_cleaned.csv
=============================================================
"""

import os
import pandas as pd
import numpy as np

# ── Paths ────────────────────────────────────────────────────
BASE   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW    = os.path.join(BASE, "data", "raw",       "Nike_Sales_Uncleaned.csv")
CLEAN  = os.path.join(BASE, "data", "processed", "nike_sales_cleaned.csv")
os.makedirs(os.path.join(BASE, "data", "processed"), exist_ok=True)

# ─────────────────────────────────────────────────────────────
# STEP 1 ─ Load Raw Data
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 1 │ LOADING RAW DATA")
print("="*60)

df = pd.read_csv(RAW)
print(f"  Rows    : {df.shape[0]}")
print(f"  Columns : {df.shape[1]}")
print(f"\n  Columns : {list(df.columns)}")

# ─────────────────────────────────────────────────────────────
# STEP 2 ─ Initial Data Quality Report
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 2 │ INITIAL QUALITY REPORT")
print("="*60)

print("\n  [MISSING VALUES]")
missing = df.isnull().sum()
print(missing[missing > 0].to_string())

print(f"\n  [DUPLICATES]")
dup_ids = df['Order_ID'].duplicated().sum()
print(f"  Duplicate Order_IDs      : {dup_ids}")
print(f"  Fully duplicate rows     : {df.duplicated().sum()}")

print(f"\n  [DATA ANOMALIES]")
print(f"  Negative Units_Sold      : {(df['Units_Sold'] < 0).sum()}")
print(f"  Zero Revenue rows        : {(df['Revenue'] == 0.0).sum()}")
print(f"  Discount > 1 (invalid)   : {(df['Discount_Applied'] > 1).sum()}")

print(f"\n  [UNIQUE REGION VALUES]")
print(f"  {sorted(df['Region'].dropna().unique())}")

print(f"\n  [UNIQUE SIZE VALUES (sample)]")
print(f"  {sorted(df['Size'].dropna().unique())[:20]}")

print(f"\n  [ORDER DATE SAMPLE]  (shows mixed formats)")
date_samples = df['Order_Date'].dropna().sample(8, random_state=42).tolist()
for d in date_samples:
    print(f"    {d}")

# Keep a copy of original row count for comparison later
original_rows = len(df)

# ─────────────────────────────────────────────────────────────
# STEP 3 ─ Fix Duplicate Order_IDs
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 3 │ HANDLING DUPLICATE ORDER_IDs")
print("="*60)

# Strategy: Keep the first occurrence; duplicates are likely data entry errors
before = len(df)
df = df.drop_duplicates(subset='Order_ID', keep='first')
after  = len(df)
print(f"  Rows removed : {before - after}")
print(f"  Rows remaining: {after}")

# ─────────────────────────────────────────────────────────────
# STEP 4 ─ Fix Date Formats (3 different formats in this dataset)
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 4 │ STANDARDIZING DATE FORMATS")
print("="*60)
print("  Formats found in data:")
print("    • YYYY-MM-DD  (e.g. 2024-03-09)")
print("    • DD-MM-YYYY  (e.g. 04-10-2024)")
print("    • YYYY/MM/DD  (e.g. 2024/09/12)")

def parse_date(val):
    """Try multiple date formats and return datetime or NaT."""
    if pd.isna(val):
        return pd.NaT
    val = str(val).strip()
    for fmt in ['%Y-%m-%d', '%d-%m-%Y', '%Y/%m/%d']:
        try:
            return pd.to_datetime(val, format=fmt)
        except ValueError:
            continue
    return pd.NaT  # could not parse

df['Order_Date'] = df['Order_Date'].apply(parse_date)

unparsed = df['Order_Date'].isna().sum()
print(f"\n  Successfully parsed : {len(df) - unparsed} rows")
print(f"  Could not parse     : {unparsed} rows (set to NaT)")

# ─────────────────────────────────────────────────────────────
# STEP 5 ─ Normalize Region Names
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 5 │ NORMALIZING REGION NAMES")
print("="*60)

region_map = {
    'bengaluru'  : 'Bangalore',
    'Bangalore'  : 'Bangalore',
    'hyderbad'   : 'Hyderabad',
    'hydrebad'   : 'Hyderabad',
    'Hyderabad'  : 'Hyderabad',
    'Hyd'        : 'Hyderabad',
    'Mumbai'     : 'Mumbai',
    'Delhi'      : 'Delhi',
    'Pune'       : 'Pune',
    'Kolkata'    : 'Kolkata',
}

print("  Mappings applied:")
for old, new in sorted(set(region_map.items())):
    if old != new:
        count = (df['Region'] == old).sum()
        print(f"    '{old}' → '{new}'  ({count} rows)")

df['Region'] = df['Region'].map(region_map).fillna(df['Region'])

print(f"\n  Clean region values: {sorted(df['Region'].dropna().unique())}")

# ─────────────────────────────────────────────────────────────
# STEP 6 ─ Handle Negative Units_Sold
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 6 │ HANDLING NEGATIVE UNITS_SOLD")
print("="*60)

neg_count = (df['Units_Sold'] < 0).sum()
print(f"  Negative values found: {neg_count}")
print("  Strategy: Tag them as 'returns' using a new column 'Is_Return'")
print("            then convert to absolute value for analysis.")

# Create a boolean flag: True if this order is a return
df['Is_Return'] = df['Units_Sold'] < 0

# Convert negative to positive (absolute quantity returned)
df['Units_Sold'] = df['Units_Sold'].abs()

print(f"  Flagged as returns   : {df['Is_Return'].sum()}")

# ─────────────────────────────────────────────────────────────
# STEP 7 ─ Handle Invalid Discounts (Discount_Applied > 1)
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 7 │ FIXING INVALID DISCOUNT VALUES")
print("="*60)

invalid_disc = (df['Discount_Applied'] > 1).sum()
print(f"  Rows with Discount > 1  : {invalid_disc}")
print("  Strategy: Cap at 1.0 (100% discount). Values like 1.25 are data errors.")

# Cap discount at 1.0
df['Discount_Applied'] = np.where(
    df['Discount_Applied'] > 1,
    1.0,
    df['Discount_Applied']
)
print(f"  Max Discount after fix  : {df['Discount_Applied'].max()}")

# ─────────────────────────────────────────────────────────────
# STEP 8 ─ Handle Missing Values
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 8 │ HANDLING MISSING VALUES")
print("="*60)

# ── Units_Sold: Fill NaN with 0 (no units recorded = no sale)
units_null = df['Units_Sold'].isna().sum()
df['Units_Sold'] = df['Units_Sold'].fillna(0)
print(f"  Units_Sold NaN → 0           ({units_null} rows)")

# ── MRP: Fill NaN with median MRP of same Product_Line
mrp_null = df['MRP'].isna().sum()
df['MRP'] = df.groupby('Product_Line')['MRP'].transform(
    lambda x: x.fillna(x.median())
)
# Any remaining NaN (product line with all NaN MRP) → overall median
df['MRP'] = df['MRP'].fillna(df['MRP'].median())
print(f"  MRP NaN → median by Product_Line ({mrp_null} rows)")

# ── Discount_Applied: Fill NaN with 0 (assume no discount applied)
disc_null = df['Discount_Applied'].isna().sum()
df['Discount_Applied'] = df['Discount_Applied'].fillna(0)
print(f"  Discount_Applied NaN → 0     ({disc_null} rows)")

# ── Revenue: Already has 0.0 values — leave as-is
#    We'll flag zero-revenue rows for investigation in EDA
df['Zero_Revenue_Flag'] = df['Revenue'] == 0.0
print(f"  Zero Revenue rows flagged    : {df['Zero_Revenue_Flag'].sum()}")

# ── Size: Mixed types (S,M,L,XL and 6,7,8...) — standardize to str
df['Size'] = df['Size'].astype(str).str.strip()
df['Size'] = df['Size'].replace('nan', 'Unknown')
print(f"  Size column standardized to string")

# ── Drop rows where Order_Date, Region, or Gender_Category is null
#    (these are critical fields — without them the row is not useful)
critical_cols   = ['Gender_Category', 'Product_Line', 'Region']
rows_before_drop = len(df)
df = df.dropna(subset=critical_cols)
rows_after_drop  = len(df)
print(f"  Rows dropped (null in critical cols): {rows_before_drop - rows_after_drop}")

# ─────────────────────────────────────────────────────────────
# STEP 9 ─ Add Derived Columns
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 9 │ ADDING DERIVED COLUMNS")
print("="*60)

# Profit Margin (%) = Profit / Revenue * 100
# Only meaningful where Revenue > 0
df['Profit_Margin_Pct'] = np.where(
    df['Revenue'] > 0,
    (df['Profit'] / df['Revenue']) * 100,
    np.nan
)

# Year and Month from Order_Date
df['Year']  = df['Order_Date'].dt.year
df['Month'] = df['Order_Date'].dt.month
df['Month_Name'] = df['Order_Date'].dt.strftime('%b')  # 'Jan', 'Feb', etc.

print("  Added: Profit_Margin_Pct")
print("  Added: Year, Month, Month_Name (from Order_Date)")

# ─────────────────────────────────────────────────────────────
# STEP 10 ─ Final Quality Check & Save
# ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("  STEP 10 │ FINAL QUALITY CHECK")
print("="*60)

print(f"\n  Original row count  : {original_rows}")
print(f"  Final row count     : {len(df)}")
print(f"  Rows removed total  : {original_rows - len(df)}")

print(f"\n  Missing values after cleaning:")
remaining_null = df.isnull().sum()
if remaining_null.sum() == 0:
    print("  ✓ No missing values remaining (except NaT in Order_Date for unparseable dates)")
else:
    print(remaining_null[remaining_null > 0].to_string())

print(f"\n  [DATA TYPES]")
print(df.dtypes)

print(f"\n  [SAMPLE CLEANED DATA]")
print(df[['Order_ID','Gender_Category','Product_Line','Region',
          'Units_Sold','MRP','Revenue','Profit','Order_Date','Is_Return']].head(8).to_string())

# Save
df.to_csv(CLEAN, index=False)
print(f"\n  ✓ Cleaned data saved to:\n    {CLEAN}")
print("\n" + "="*60)
print("  DATA CLEANING COMPLETE")
print("="*60 + "\n")
