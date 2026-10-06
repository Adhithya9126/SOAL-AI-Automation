"""
Task 3 - Data Validation: Student Dataset Cleaning
Identifies and cleans missing values, invalid marks (< 0 or > 100), and duplicates.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(BASE_DIR, "students.csv")

def audit_and_clean_data(csv_path: str = DEFAULT_CSV) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip().str.lower()
    mark_col = next((c for c in df.columns if "mark" in c or "score" in c), "mark")

    initial_count = len(df)
    missing_count = int(df.isnull().sum().sum())
    duplicate_count = int(df.duplicated().sum())

    marks_numeric = pd.to_numeric(df[mark_col], errors="coerce")
    invalid_marks_count = int(marks_numeric.isna().sum() + ((marks_numeric < 0) | (marks_numeric > 100)).sum())

    # Cleaning operations
    cleaned_df = df.drop_duplicates().copy()
    cleaned_df[mark_col] = pd.to_numeric(cleaned_df[mark_col], errors="coerce")
    cleaned_df = cleaned_df.dropna(subset=[mark_col])
    cleaned_df = cleaned_df[(cleaned_df[mark_col] >= 0) & (cleaned_df[mark_col] <= 100)]

    stats = {
        "initial_records": initial_count,
        "cleaned_records": len(cleaned_df),
        "duplicates_removed": duplicate_count,
        "invalid_records_count": missing_count + duplicate_count + invalid_marks_count
    }
    return cleaned_df, stats

if __name__ == "__main__":
    cleaned_df, report = audit_and_clean_data()
    print(f"Initial Records : {report['initial_records']}")
    print(f"Cleaned Records : {report['cleaned_records']}")
    print(f"Duplicates      : {report['duplicates_removed']}")
    print(f"Total Anomalies : {report['invalid_records_count']}")