"""
Task 4 - Daily Challenge: Open-Ended Real-World Placement EDA
Loads the official placement dataset from datasets/, identifies columns,
cleans quality issues, and produces an automated executive summary report.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Directly accesses your official dataset in the root datasets folder
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def run_placement_pipeline(csv_path: str = CSV_PATH) -> dict:
    df = pd.read_csv(csv_path)

    # 1. Understand columns
    total_records = len(df)
    columns_list = list(df.columns)

    # 2. Identify anomalies
    null_counts = df.isnull().sum().to_dict()
    duplicate_rows = int(df.duplicated().sum())

    # 3. Clean dataset
    clean_df = df.drop_duplicates().copy()

    # 4. Placement metrics
    placement_rate = round((clean_df["Placed"].str.strip().str.lower() == "yes").mean() * 100, 2)
    dept_distribution = clean_df["Department"].value_counts().to_dict()
    avg_cgpa = round(clean_df["CGPA"].mean(), 2)
    avg_technical = round(clean_df["Technical_Score"].mean(), 2)

    return {
        "total_records": total_records,
        "columns": columns_list,
        "duplicate_rows": duplicate_rows,
        "null_counts": null_counts,
        "placement_rate_pct": placement_rate,
        "average_cgpa": avg_cgpa,
        "average_technical_score": avg_technical,
        "department_distribution": dept_distribution
    }

if __name__ == "__main__":
    summary = run_placement_pipeline()
    print("=" * 60)
    print("        REAL-WORLD PLACEMENT DATASET SUMMARY REPORT")
    print("=" * 60)
    print(f"Dataset Records Loaded    : {summary['total_records']}")
    print(f"Total Columns ({len(summary['columns'])})         : {', '.join(summary['columns'][:6])}...")
    print(f"Duplicates Detected       : {summary['duplicate_rows']}")
    print(f"College Placement Rate    : {summary['placement_rate_pct']}%")
    print(f"Class Average CGPA        : {summary['average_cgpa']}")
    print(f"Class Average Tech Score  : {summary['average_technical_score']}")
    print("-" * 60)
    print("Department Breakdown:")
    for dept, count in summary["department_distribution"].items():
        print(f"  • {dept:<15}: {count} students")
    print("=" * 60)