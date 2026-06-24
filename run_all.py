"""
run_all.py — Run the complete Nike Sales analysis pipeline in order.

Usage:
    python run_all.py
"""

import subprocess
import sys
import os
import time

BASE    = os.path.dirname(os.path.abspath(__file__))
NB_DIR  = os.path.join(BASE, "notebooks")

scripts = [
    ("01 │ Data Cleaning",       "01_data_cleaning.py"),
    ("02 │ EDA",                 "02_eda.py"),
    ("03 │ Time Series",         "03_time_series.py"),
    ("04 │ Advanced Analysis",   "04_advanced_analysis.py"),
    ("05 │ Insights & Report",   "05_insights_summary.py"),
]

print("\n" + "█"*62)
print("  NIKE SALES DATA ANALYSIS — FULL PIPELINE")
print("█"*62)

total_start = time.time()
errors = []

for label, script in scripts:
    path  = os.path.join(NB_DIR, script)
    start = time.time()
    print(f"\n▶  Running {label} ...")
    print("─" * 62)
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    result = subprocess.run([sys.executable, path], capture_output=False, env=env)
    elapsed = time.time() - start
    if result.returncode == 0:
        print(f"─" * 62)
        print(f"  ✓ {label} completed in {elapsed:.1f}s")
    else:
        print(f"  ✗ {label} FAILED (exit code {result.returncode})")
        errors.append(label)

total_elapsed = time.time() - total_start

print("\n" + "█"*62)
if errors:
    print(f"  PIPELINE FINISHED WITH ERRORS:")
    for e in errors:
        print(f"    ✗ {e}")
else:
    print(f"  PIPELINE COMPLETE ✓  ({total_elapsed:.1f}s total)")
    print(f"\n  Outputs:")
    print(f"    📊 Figures  → outputs/figures/")
    print(f"    📄 Report   → outputs/reports/summary_report.md")
    print(f"    🗃  Clean CSV → data/processed/nike_sales_cleaned.csv")
print("█"*62 + "\n")
