"""
Task 1 - Foundation: Student CSV Reader
Reads 'students.csv' using dynamic path resolution.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(BASE_DIR, "students.csv")

def get_student_count(csv_path: str = DEFAULT_CSV) -> int:
    df = pd.read_csv(csv_path)
    return len(df)

if __name__ == "__main__":
    total = get_student_count()
    print(f"Total students in dataset: {total}")