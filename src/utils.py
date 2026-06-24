"""
utils.py — Helper functions for Nike Sales Data Analysis

Import in notebooks like:
    import sys
    sys.path.append('../src')
    from utils import normalize_city, parse_dates
"""

import pandas as pd
import numpy as np


CITY_MAP = {
    'bengaluru': 'Bangalore',
    'Bangalore': 'Bangalore',
    'hyderbad': 'Hyderabad',
    'Hyderabad': 'Hyderabad',
    'Hyd': 'Hyderabad',
    'hydrebad': 'Hyderabad',
    'Mumbai': 'Mumbai',
    'Delhi': 'Delhi',
    'Pune': 'Pune',
    'Kolkata': 'Kolkata',
}


def normalize_city(city: str) -> str:
    """Normalize inconsistent city/region names."""
    if pd.isna(city):
        return city
    return CITY_MAP.get(str(city).strip(), str(city).strip())


def parse_dates(series: pd.Series) -> pd.Series:
    """Parse a mixed-format date column to datetime."""
    return pd.to_datetime(series, dayfirst=False, format='mixed', errors='coerce')


def load_raw(path: str = '../data/raw/Nike_Sales_Uncleaned.csv') -> pd.DataFrame:
    """Load the raw Nike sales dataset."""
    return pd.read_csv(path)


def load_clean(path: str = '../data/processed/nike_sales_cleaned.csv') -> pd.DataFrame:
    """Load the cleaned Nike sales dataset."""
    return pd.read_csv(path, parse_dates=['Order_Date'])


def basic_info(df: pd.DataFrame) -> None:
    """Print basic dataset info useful for EDA."""
    print(f"Shape: {df.shape}")
    print(f"\nMissing values:\n{df.isnull().sum()}")
    print(f"\nDtypes:\n{df.dtypes}")
    print(f"\nDuplicates: {df.duplicated().sum()}")
