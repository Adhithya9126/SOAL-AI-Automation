"""
Task 4 - Daily Challenge: Automated Student Report Generator
Generates 'student_report.txt' in the exact required format:
Total Students: XX
Average Mark: XX
Topper: XXXXX
Eng. Students: XX
CSE Students: XX
Invalid Records: XX
"""

import pandas as pd

def generate_student_report(input_csv: str, output_txt: str = "student_report.txt") -> str:
    df = pd.read_csv(input_csv)
    initial_count = len(df)

    # Track anomalies
    duplicates = df.duplicated().sum()
    marks_raw = pd.to_numeric(df["mark"], errors="coerce")
    invalid_marks = marks_raw.isna().sum() + ((marks_raw < 0) | (marks_raw > 100)).sum()
    invalid_records_total = int(duplicates + invalid_marks)

    # Clean dataset
    clean_df = df.drop_duplicates().copy()
    clean_df["mark"] = pd.to_numeric(clean_df["mark"], errors="coerce")
    clean_df = clean_df.dropna(subset=["mark"])
    clean_df = clean_df[(clean_df["mark"] >= 0) & (clean_df["mark"] <= 100)]

    # Compute required metrics
    total_valid_students = len(clean_df)
    avg_mark = round(clean_df["mark"].mean(), 2) if total_valid_students > 0 else 0
    topper_row = clean_df.loc[clean_df["mark"].idxmax()] if total_valid_students > 0 else None
    topper_name = topper_row["name"] if topper_row is not None else "N/A"

    dept = clean_df["department"].astype(str).str.strip().str.upper()
    cse_count = dept.str.contains(r"\bCSE\b|\bCS\b|COMPUTER SCIENCE", regex=True).sum()
    eng_count = total_valid_students

    # Format report content
    report_content = (
        f"Total Students: {total_valid_students}\n\n"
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
    report = generate_student_report("students.csv")
    print("Generated student_report.txt:\n")
    print(report)