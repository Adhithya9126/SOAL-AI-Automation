"""
Task 4 - Daily Challenge: Student Dataset Cleaning & Aggregation
Cleans invalid marks, removes duplicates, and computes key metrics.
"""

import pandas as pd

def process_student_marks(csv_path: str, mark_column: str = "mark") -> dict:
    df = pd.read_csv(csv_path)

    # 1. Deduplication
    initial_count = len(df)
    df = df.drop_duplicates()
    duplicates_removed = initial_count - len(df)

    # 2. Filter valid marks (0-100) and drop nulls
    df[mark_column] = pd.to_numeric(df[mark_column], errors="coerce")
    df = df.dropna(subset=[mark_column])
    df = df[(df[mark_column] >= 0) & (df[mark_column] <= 100)]

    marks = df[mark_column]

    # 3. Highest mark
    highest = marks.max()

    # 4. Second highest mark
    top_unique = marks.drop_duplicates().nlargest(2).tolist()
    second_highest = top_unique[1] if len(top_unique) > 1 else None

    # 5. Average mark
    average = marks.mean()

    # 6. Count students above 75
    above_75 = (marks > 75).sum()

    return {
        "cleaned_records": len(df),
        "duplicates_removed": duplicates_removed,
        "highest_mark": highest,
        "second_highest_mark": second_highest,
        "average_mark": round(average, 2),
        "students_above_75": int(above_75)
    }

if __name__ == "__main__":
    mock_data = {
        "student_id": [1, 2, 3, 4, 5, 5, 6, 7],
        "name": ["A", "B", "C", "D", "E", "E", "F", "G"],
        "mark": [92, 74, 88, -10, 88, 88, 105, 76]
    }
    pd.DataFrame(mock_data).to_csv("sample_students.csv", index=False)

    summary = process_student_marks("sample_students.csv")
    for k, v in summary.items():
        print(f"{k.replace('_', ' ').title()}: {v}")