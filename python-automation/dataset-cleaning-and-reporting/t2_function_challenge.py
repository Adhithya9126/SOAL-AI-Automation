"""
Task 2 - Function Challenge: Academic & Department Analytics
Calculates:
- Highest mark
- Lowest mark
- Average mark
- Number of Engineering students
- Number of Computer Science (CS/CSE) students
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(BASE_DIR, "students.csv")

def analyze_student_performance(csv_path: str = DEFAULT_CSV) -> dict:
    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip().str.lower()

    # Detect mark and department columns
    mark_col = next((c for c in df.columns if "mark" in c or "score" in c), "mark")
    dept_col = next((c for c in df.columns if "dept" in c or "branch" in c or "department" in c), "department")

    marks = pd.to_numeric(df[mark_col], errors="coerce").dropna()
    dept = df[dept_col].astype(str).str.strip().str.upper()

    return {
        "highest_mark": marks.max(),
        "lowest_mark": marks.min(),
        "average_mark": round(marks.mean(), 2),
        "engineering_students": len(df),
        "cs_students": int(dept.str.contains(r"\bCS\b|\bCSE\b|COMPUTER SCIENCE", regex=True).sum())
    }

if __name__ == "__main__":
    stats = analyze_student_performance()
    print(f"Highest Mark        : {stats['highest_mark']}")
    print(f"Lowest Mark         : {stats['lowest_mark']}")
    print(f"Average Mark        : {stats['average_mark']}")
    print(f"Engineering Students: {stats['engineering_students']}")
    print(f"CS Students         : {stats['cs_students']}")