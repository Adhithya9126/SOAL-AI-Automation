"""
Task 4 - Daily Challenge: Messy Student Dataset Cleaning & Report
Cleans missing values, whitespace, invalid scores, and formats a summary report.
"""

import pandas as pd

def clean_and_report_students(csv_path: str, mark_col: str = "mark", name_col: str = "name") -> pd.DataFrame:
    df = pd.read_csv(csv_path)

    # Standardize column headers
    df.columns = df.columns.str.strip().str.lower()
    mark_col = mark_col.lower()
    name_col = name_col.lower()

    # 1. Deduplication
    df = df.drop_duplicates()

    # 2. Clean name column (strip whitespace, capitalize)
    if name_col in df.columns:
        df[name_col] = df[name_col].astype(str).str.strip().str.title()
        df = df[df[name_col] != "Nan"]

    # 3. Clean marks (convert to numeric, drop NaNs, filter valid 0-100 range)
    df[mark_col] = pd.to_numeric(df[mark_col], errors="coerce")
    df = df.dropna(subset=[mark_col])
    df = df[(df[mark_col] >= 0) & (df[mark_col] <= 100)]

    # 4. Generate Performance Report
    marks = df[mark_col]
    print("=" * 40)
    print("      STUDENT PERFORMANCE REPORT")
    print("=" * 40)
    print(f"Total Valid Records : {len(df)}")
    print(f"Average Mark        : {marks.mean():.2f}")
    print(f"Highest Mark        : {marks.max():.2f}")
    print(f"Lowest Mark         : {marks.min():.2f}")
    print(f"Passed (>= 50)      : {(marks >= 50).sum()}")
    print(f"Distinction (> 75)  : {(marks > 75).sum()}")
    print("=" * 40)

    return df

if __name__ == "__main__":
    # Generate mock messy CSV for demonstration
    messy_data = {
        "Name ": [" arun ", "PRIYA", "karthik", "Divya", "Divya", None, "Invalid"],
        "Mark": [78, "92", 65, 88, 88, 50, -15]
    }
    pd.DataFrame(messy_data).to_csv("messy_students.csv", index=False)

    cleaned_df = clean_and_report_students("messy_students.csv")