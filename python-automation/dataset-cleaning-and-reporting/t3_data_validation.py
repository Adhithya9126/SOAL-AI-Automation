"""
Task 3 - Data Validation: Student Dataset Cleaning
Identifies and cleans:
- Missing values (NaN)
- Invalid marks (< 0 or > 100)
- Duplicate records
"""

import pandas as pd

def audit_and_clean_data(csv_path: str) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(csv_path)
    initial_count = len(df)

    # 1. Identify missing values
    missing_count = df.isnull().sum().sum()

    # 2. Identify duplicate records
    duplicate_count = df.duplicated().sum()

    # 3. Identify invalid marks
    marks_numeric = pd.to_numeric(df["mark"], errors="coerce")
    invalid_marks_count = marks_numeric.isna().sum() + ((marks_numeric < 0) | (marks_numeric > 100)).sum()

    # Total invalid records before cleaning
    total_invalid_issues = int(missing_count + duplicate_count + invalid_marks_count)

    # Cleaning operations
    cleaned_df = df.drop_duplicates().copy()
    cleaned_df["mark"] = pd.to_numeric(cleaned_df["mark"], errors="coerce")
    cleaned_df = cleaned_df.dropna(subset=["mark"])
    cleaned_df = cleaned_df[(cleaned_df["mark"] >= 0) & (cleaned_df["mark"] <= 100)]

    stats = {
        "initial_records": initial_count,
        "cleaned_records": len(cleaned_df),
        "duplicates_removed": int(duplicate_count),
        "invalid_records_count": total_invalid_issues
    }
    return cleaned_df, stats

if __name__ == "__main__":
    # Test with deliberate anomalies
    messy_test_data = {
        "student_id": [1, 2, 2, 3, 4, 5],
        "name": ["Arun", "Priya", "Priya", "Rahul", "Meena", "Karthik"],
        "department": ["CSE", "ECE", "ECE", "CSE", "IT", "Mechanical"],
        "mark": [85, 92, 92, -15, None, 120]  # Duplicates, negative, null, >100
    }
    pd.DataFrame(messy_test_data).to_csv("messy_test_students.csv", index=False)

    cleaned, report = audit_and_clean_data("messy_test_students.csv")
    print(f"Initial Records : {report['initial_records']}")
    print(f"Cleaned Records : {report['cleaned_records']}")
    print(f"Invalid Issues  : {report['invalid_records_count']}")