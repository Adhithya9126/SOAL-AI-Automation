"""
Task 4 - Daily Challenge: Messy Student Dataset Cleaning & Report
Directly reads and cleans 'messy_students.csv'.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "messy_students.csv")

def clean_and_report_students(csv_path: str = CSV_PATH) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip().str.lower()

    initial_rows = len(df)
    df = df.drop_duplicates()

    if "name" in df.columns:
        df["name"] = df["name"].astype(str).str.strip().str.title()
        df = df[~df["name"].isin(["Nan", "None", ""])]

    df["mark"] = pd.to_numeric(df["mark"], errors="coerce")
    df = df.dropna(subset=["mark"])
    df = df[(df["mark"] >= 0) & (df["mark"] <= 100)]

    marks = df["mark"]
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
    clean_and_report_students()