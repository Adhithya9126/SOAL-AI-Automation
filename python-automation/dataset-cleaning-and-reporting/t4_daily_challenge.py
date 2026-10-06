"""
Task 4 - Daily Challenge: Automated Student Report Generator
Cleans anomalies from 'students.csv' and outputs 'student_report.txt'.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(BASE_DIR, "students.csv")
DEFAULT_TXT = os.path.join(BASE_DIR, "student_report.txt")

def generate_student_report(input_csv: str = DEFAULT_CSV, output_txt: str = DEFAULT_TXT) -> str:
    df = pd.read_csv(input_csv)
    df.columns = df.columns.str.strip().str.lower()

    mark_col = next((c for c in df.columns if "mark" in c or "score" in c), "mark")
    name_col = next((c for c in df.columns if "name" in c or "student" in c), "name")
    dept_col = next((c for c in df.columns if "dept" in c or "branch" in c or "department" in c), "department")

    duplicates = int(df.duplicated().sum())
    marks_raw = pd.to_numeric(df[mark_col], errors="coerce")
    invalid_marks = int(marks_raw.isna().sum() + ((marks_raw < 0) | (marks_raw > 100)).sum())
    invalid_records_total = duplicates + invalid_marks

    # Cleaning
    clean_df = df.drop_duplicates().copy()
    clean_df[mark_col] = pd.to_numeric(clean_df[mark_col], errors="coerce")
    clean_df = clean_df.dropna(subset=[mark_col])
    clean_df = clean_df[(clean_df[mark_col] >= 0) & (clean_df[mark_col] <= 100)]

    total_valid = len(clean_df)
    avg_mark = round(clean_df[mark_col].mean(), 2) if total_valid > 0 else 0.0
    topper_row = clean_df.loc[clean_df[mark_col].idxmax()] if total_valid > 0 else None
    topper_name = topper_row[name_col] if topper_row is not None else "N/A"

    dept = clean_df[dept_col].astype(str).str.strip().str.upper()
    cse_count = int(dept.str.contains(r"\bCSE\b|\bCS\b|COMPUTER SCIENCE", regex=True).sum())
    eng_count = total_valid

    report_content = (
        f"Total Students: {total_valid}\n\n"
        f"Average Mark: {avg_mark}\n\n"
        f"Topper: {topper_name}\n\n"
        f"Eng. Students: {eng_count}\n\n"
        f"CSE Students: {cse_count}\n\n"
        f"Invalid Records: {invalid_records_total}\n"
    )

    with open(output_txt, "w") as f:
        f.write(report_content)

    return report_content

if __name__ == "__main__":
    report = generate_student_report()
    print("Generated student_report.txt:\n")
    print(report)