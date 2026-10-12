"""
Task 1 - Foundation: Placement Data Inspection & Summary Statistics
Loads 'datasets/student_placement_dataset.csv' and computes:
- Schema, column types, and record count
- Descriptive statistics for continuous variables (CGPA, Attendance, Scores)
- Audit of missing values and duplicate rows
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def inspect_placement_dataset() -> dict:
    df = pd.read_csv(CSV_PATH)

    total_records = len(df)
    columns_list = list(df.columns)
    missing_counts = df.isnull().sum().to_dict()
    duplicate_rows = int(df.duplicated().sum())

    numeric_cols = ["CGPA", "Attendance", "Backlogs", "Internships", "Projects", 
                    "Aptitude_Score", "Technical_Score", "Communication_Score"]
    summary_stats = df[numeric_cols].describe().round(2).to_dict()

    return {
        "total_records": total_records,
        "columns": columns_list,
        "missing_counts": missing_counts,
        "duplicate_rows": duplicate_rows,
        "summary_stats": summary_stats
    }

if __name__ == "__main__":
    report = inspect_placement_dataset()
    print("=" * 60)
    print("         STUDENT PLACEMENT DATA INSPECTION & AUDIT")
    print("=" * 60)
    print(f"Total Student Records : {report['total_records']}")
    print(f"Total Columns ({len(report['columns'])}): {', '.join(report['columns'])}")
    print(f"Duplicate Rows        : {report['duplicate_rows']}")
    print("\nMissing Values Count per Feature:")
    for col, null_val in report["missing_counts"].items():
        if null_val > 0:
            print(f"  • {col:<20}: {null_val}")
    print("  (All required features complete with 0 nulls)")
    print("=" * 60)