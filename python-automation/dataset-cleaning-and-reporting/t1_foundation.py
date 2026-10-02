"""
Task 1 - Foundation: Student CSV Reader
Reads the student dataset and calculates the total student count.
"""

import pandas as pd

def get_student_count(csv_path: str) -> int:
    df = pd.read_csv(csv_path)
    return len(df)

if __name__ == "__main__":
    # Create sample CSV for testing if real file is not in directory
    sample_data = {
        "student_id": [101, 102, 103, 104, 105, 106],
        "name": ["Aarthi", "Abisek", "Adhithya", "Dharshini", "Ezhilan", "Gokul"],
        "department": ["CSE", "ECE", "CSE", "IT", "Mechanical", "CSE"],
        "mark": [88, 74, 95, 62, 79, 91]
    }
    pd.DataFrame(sample_data).to_csv("students.csv", index=False)

    total_students = get_student_count("students.csv")
    print(f"Total students in dataset: {total_students}")