"""
Task 2 - Function Challenge: Assessment Part B - Pandas Pipeline
Demonstrates end-to-end data hygiene:
- Loading and inspecting data
- Handling missing values and removing duplicates
- Validating ranges (e.g. attendance in [0, 100], scores >= 0)
- Filtering records and group aggregation
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "students_performance_dataset.csv"))

def run_pandas_pipeline() -> dict:
    df = pd.read_csv(CSV_PATH)
    initial_count = len(df)

    # 1. Deduplication
    clean_df = df.drop_duplicates(subset=["Student_ID"]).copy()
    duplicates_removed = initial_count - len(clean_df)

    # 2. Handle missing values (numeric median imputation)
    numeric_cols = clean_df.select_dtypes(include=["number"]).columns
    clean_df[numeric_cols] = clean_df[numeric_cols].fillna(clean_df[numeric_cols].median())

    # 3. Value Validation constraints
    clean_df = clean_df[(clean_df["Attendance (%)"] >= 0) & (clean_df["Attendance (%)"] <= 100)]
    clean_df = clean_df[(clean_df["Total_Score"] >= 0) & (clean_df["Total_Score"] <= 100)]

    # 4. Conditional Filtering: High engagement students
    high_achievers = clean_df[(clean_df["Attendance (%)"] >= 80) & (clean_df["Total_Score"] >= 75)]

    # 5. Group and Aggregate: Department summary
    dept_summary = clean_df.groupby("Department").agg(
        Student_Count=("Student_ID", "count"),
        Avg_Attendance=("Attendance (%)", "mean"),
        Avg_Score=("Total_Score", "mean"),
        Top_Score=("Total_Score", "max")
    ).round(2)

    return {
        "initial_count": initial_count,
        "clean_count": len(clean_df),
        "duplicates_removed": duplicates_removed,
        "high_achievers_count": len(high_achievers),
        "dept_summary": dept_summary
    }

if __name__ == "__main__":
    res = run_pandas_pipeline()
    print("=" * 65)
    print("        ASSESSMENT PART B: PANDAS DATA PIPELINE")
    print("=" * 65)
    print(f"Records Processed    : {res['initial_count']}")
    print(f"Clean Valid Records  : {res['clean_count']}")
    print(f"Duplicates Removed   : {res['duplicates_removed']}")
    print(f"High Achievers Filter: {res['high_achievers_count']} students (Attendance>=80%, Score>=75)")
    print("\nDepartment Aggregation Table:")
    print(res["dept_summary"])
    print("=" * 65)