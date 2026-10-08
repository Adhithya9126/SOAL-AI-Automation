"""
Task 2 - Function Challenge: Subject Performance & Dispersion Comparison
Calculates Mean, Median, Min, Max, and Standard Deviation for Python vs. SQL.
Determines and justifies which subject has greater variation.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "students_marks.csv")

def compare_subject_performance(csv_path: str = CSV_PATH) -> dict:
    df = pd.read_csv(csv_path)

    python_marks = df["Python_Mark"]
    sql_marks = df["SQL_Mark"]

    stats_python = {
        "mean": round(python_marks.mean(), 2),
        "median": python_marks.median(),
        "min": python_marks.min(),
        "max": python_marks.max(),
        "std_dev": round(python_marks.std(), 2)
    }

    stats_sql = {
        "mean": round(sql_marks.mean(), 2),
        "median": sql_marks.median(),
        "min": sql_marks.min(),
        "max": sql_marks.max(),
        "std_dev": round(sql_marks.std(), 2)
    }

    # Compare variation
    greater_variation = "Python" if stats_python["std_dev"] > stats_sql["std_dev"] else "SQL"

    return {
        "python": stats_python,
        "sql": stats_sql,
        "greater_variation": greater_variation
    }

if __name__ == "__main__":
    report = compare_subject_performance()
    print("=" * 50)
    print("       PYTHON VS. SQL PERFORMANCE COMPARISON")
    print("=" * 50)
    print(f"Metric              Python          SQL")
    print(f"----------------------------------------")
    print(f"Mean              : {report['python']['mean']:<15} {report['sql']['mean']}")
    print(f"Median            : {report['python']['median']:<15} {report['sql']['median']}")
    print(f"Minimum           : {report['python']['min']:<15} {report['sql']['min']}")
    print(f"Maximum           : {report['python']['max']:<15} {report['sql']['max']}")
    print(f"Std Deviation     : {report['python']['std_dev']:<15} {report['sql']['std_dev']}")
    print("=" * 50)
    print(f"Conclusion: {report['greater_variation']} has greater variation in student performance")
    print(f"because its standard deviation ({report[report['greater_variation'].lower()]['std_dev']}) is higher.")
    print("=" * 50)