"""
Task 2 - Function Challenge: Academic & Department Analytics
Calculates:
- Highest mark
- Lowest mark
- Average mark
- Number of Engineering students
- Number of Computer Science (CS/CSE) students
"""

import pandas as pd

def analyze_student_performance(csv_path: str) -> dict:
    df = pd.read_csv(csv_path)
    
    # Standardize column headers
    df.columns = df.columns.str.strip().str.lower()
    
    marks = pd.to_numeric(df["mark"], errors="coerce").dropna()
    dept = df["department"].astype(str).str.strip().str.upper()

    highest = marks.max()
    lowest = marks.min()
    average = round(marks.mean(), 2)

    # Count CS / CSE students
    cs_students = dept.str.contains(r"\bCS\b|\bCSE\b|COMPUTER SCIENCE", regex=True).sum()
    
    # All students enrolled in engineering programs
    engineering_students = len(df)

    return {
        "highest_mark": highest,
        "lowest_mark": lowest,
        "average_mark": average,
        "engineering_students": int(engineering_students),
        "cs_students": int(cs_students)
    }

if __name__ == "__main__":
    results = analyze_student_performance("students.csv")
    print(f"Highest Mark        : {results['highest_mark']}")
    print(f"Lowest Mark         : {results['lowest_mark']}")
    print(f"Average Mark        : {results['average_mark']}")
    print(f"Engineering Students: {results['engineering_students']}")
    print(f"CS Students         : {results['cs_students']}")