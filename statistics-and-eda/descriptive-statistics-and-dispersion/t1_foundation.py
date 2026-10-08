"""
Task 1 - Foundation: Student Performance Metrics
Calculates:
- Total number of students
- Average Python mark
- Average SQL mark
- Overall highest mark
- Overall lowest mark
- Median mark across all subjects
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "students_marks.csv")

def calculate_foundation_stats(csv_path: str = CSV_PATH) -> dict:
    df = pd.read_csv(csv_path)

    total_students = len(df)
    avg_python = round(df["Python_Mark"].mean(), 2)
    avg_sql = round(df["SQL_Mark"].mean(), 2)

    # Combined marks across subjects
    all_marks = pd.concat([df["Python_Mark"], df["SQL_Mark"], df["Aptitude_Mark"]])
    highest_mark = all_marks.max()
    lowest_mark = all_marks.min()
    median_mark = all_marks.median()

    return {
        "total_students": total_students,
        "average_python_mark": avg_python,
        "average_sql_mark": avg_sql,
        "highest_mark": highest_mark,
        "lowest_mark": lowest_mark,
        "median_mark": median_mark
    }

if __name__ == "__main__":
    results = calculate_foundation_stats()
    print("=" * 45)
    print("      STUDENT PERFORMANCE FOUNDATION")
    print("=" * 45)
    print(f"Total Students       : {results['total_students']}")
    print(f"Average Python Mark  : {results['average_python_mark']}")
    print(f"Average SQL Mark     : {results['average_sql_mark']}")
    print(f"Overall Highest Mark : {results['highest_mark']}")
    print(f"Overall Lowest Mark  : {results['lowest_mark']}")
    print(f"Overall Median Mark  : {results['median_mark']}")
    print("=" * 45)