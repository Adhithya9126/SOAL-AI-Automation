"""
Task 3 - Data Validation: Student Lookup
Searches for a student by name (case-insensitive).
"""

def search_student(students: list[dict], query_name: str) -> str:
    cleaned_query = query_name.strip().lower()

    for student in students:
        if student.get("name", "").strip().lower() == cleaned_query:
            return f"Name: {student['name']}\nMark: {student['mark']}"

    return "Student not found"

if __name__ == "__main__":
    student_records = [
        {"name": "Arun", "mark": 78},
        {"name": "Priya", "mark": 92},
        {"name": "Santhiya", "mark": 92},
        {"name": "Divya", "mark": 88}
    ]

    # Test existing student
    print(search_student(student_records, "Santhiya"))
    print("-" * 20)
    # Test non-existing student
    print(search_student(student_records, "Ravi"))