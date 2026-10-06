"""
Task 4 - Daily Challenge: Messy Student Dataset Cleaning & Report
Loads 'messy_students.csv', cleans anomalies (duplicates, whitespace, NaNs, 
invalid mark bounds), and generates a performance report.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(BASE_DIR, "messy_students.csv")

def clean_and_report_students(csv_path: str = DEFAULT_CSV, name_col: str = "name", mark_col: str = "mark") -> pd.DataFrame:
    df = pd.read_csv(csv_path)

    # Standardize column headers
    df.columns = df.columns.str.strip().str.lower()
    name_col = name_col.lower()
    mark_col = mark_col.lower()

    initial_rows = len(df)

    # 1. Deduplication
    df = df.drop_duplicates()

    # 2. Clean name column (strip whitespace, proper title case, remove empty/null names)
    if name_col in df.columns:
        df[name_col] = df[name_col].astype(str).str.strip().str.title()
        df = df[~df[name_col].isin(["Nan", "None", ""])]

    # 3. Clean marks (convert to numeric, drop NaNs, bound between 0 and 100)
    df[mark_col] = pd.to_numeric(df[mark_col], errors="coerce")
    df = df.dropna(subset=[mark_col])
    df = df[(df[mark_col] >= 0) & (df[mark_col] <= 100)]

    # 4. Generate Performance Report
    marks = df[mark_col]
    print("=" * 45)
    print("         STUDENT PERFORMANCE REPORT")
    print("=" * 45)
    print(f"Original Records       : {initial_rows}")
    print(f"Cleaned Valid Records  : {len(df)}")
    print(f"Class Average Mark     : {marks.mean():.2f}")
    print(f"Highest Mark           : {marks.max():.2f}")
    print(f"Lowest Mark            : {marks.min():.2f}")
    print(f"Pass Count (>= 50)     : {(marks >= 50).sum()}")
    print(f"Distinction (> 75)     : {(marks > 75).sum()}")
    print("=" * 45)

    return df

if __name__ == "__main__":
    cleaned_df = clean_and_report_students()