"""
Task 3 - Data Validation: Automated Data Cleaning Challenge
Generates a messy dataset containing:
- Missing marks
- Duplicate students
- Invalid attendance values (<0 or >100)
- Marks > 100
- Mixed/incorrect data types

Detects, cleans, imputes, and displays records before vs after.
"""

import pandas as pd
import numpy as np

def clean_messy_student_data() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    # Synthesize deliberate data quality anomalies
    messy_records = {
        "Student_ID": [101, 102, 102, 103, 104, 105, 106, 107],
        "Name": ["Arun", "Priya", "Priya", "Rahul", "Meena", "Karthik", "Divya", "Sanjay"],
        "Department": ["AI", "Data", "Data", "AI", "HR", "Data", "AI", "Web"],
        "Attendance": [85, 92, 92, 115, -10, 95, 78, 70],  # 115 and -10 invalid
        "Mark": [88, "90", "90", None, 140, 75, 82, "Invalid"]  # Mixed string, null, >100, string error
    }
    raw_df = pd.DataFrame(messy_records)
    initial_count = len(raw_df)

    # 1. Remove duplicate rows
    df = raw_df.drop_duplicates(subset=["Student_ID"]).copy()

    # 2. Fix attendance range (0 - 100)
    df["Attendance"] = pd.to_numeric(df["Attendance"], errors="coerce")
    df = df[(df["Attendance"] >= 0) & (df["Attendance"] <= 100)]

    # 3. Clean marks column (convert to numeric, drop corrupt/string errors)
    df["Mark"] = pd.to_numeric(df["Mark"], errors="coerce")
    df = df[(df["Mark"].isna()) | ((df["Mark"] >= 0) & (df["Mark"] <= 100))]

    # 4. Handle missing values: impute median mark
    median_mark = df["Mark"].median()
    df["Mark"] = df["Mark"].fillna(median_mark)

    final_count = len(df)

    metrics = {
        "records_before": initial_count,
        "records_after": final_count,
        "duplicates_removed": initial_count - len(raw_df.drop_duplicates(subset=['Student_ID'])),
        "imputed_value": round(median_mark, 2)
    }

    return raw_df, df, metrics

if __name__ == "__main__":
    raw_df, cleaned_df, stats = clean_messy_student_data()
    print("=" * 55)
    print("           DATA QUALITY CLEANING CHALLENGE")
    print("=" * 55)
    print(f"Total Records Before Cleaning : {stats['records_before']}")
    print(f"Total Records After Cleaning  : {stats['records_after']}")
    print(f"Duplicates Removed            : {stats['duplicates_removed']}")
    print(f"Median Mark Imputed           : {stats['imputed_value']}")
    print("-" * 55)
    print("Cleaned Valid Dataset:\n", cleaned_df.to_string(index=False))
    print("=" * 55)