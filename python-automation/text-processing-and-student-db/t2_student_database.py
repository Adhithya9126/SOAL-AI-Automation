"""
Task 2 - Function Challenge: Student Database Analytics
Performs aggregation operations on student records.
"""

def analyze_students(students: list[dict]) -> dict:
    if not students:
        raise ValueError("Student list cannot be empty.")

    # 1. Topper
    topper = max(students, key=lambda s: s["mark"])

    # 2. Average mark
    total_marks = sum(s["mark"] for s in students)
    avg_mark = total_marks / len(students)

    # 3. Students above 80
    above_80 = [s["name"] for s in students if s["mark"] > 80]

    # 4. Lowest scorer
    lowest_scorer = min(students, key=lambda s: s["mark"])

    # 5. Count students above average
    above_avg_count = sum(1 for s in students if s["mark"] > avg_mark)

    return {
        "topper": topper,
        "average": round(avg_mark, 2),
        "students_above_80": above_80,
        "lowest_scorer": lowest_scorer,
        "count_above_average": above_avg_count
    }

if __name__ == "__main__":
    students_data = [
        {"name": "Arun", "mark": 78},
        {"name": "Priya", "mark": 92},
        {"name": "Karthik", "mark": 65},
        {"name": "Divya", "mark": 88}
    ]

    report = analyze_students(students_data)
    print(f"Topper: {report['topper']['name']} ({report['topper']['mark']})")
    print(f"Average: {report['average']}")
    print(f"Students above 80: {', '.join(report['students_above_80'])}")
    print(f"Lowest Scorer: {report['lowest_scorer']['name']} ({report['lowest_scorer']['mark']})")
    print(f"Students Above Average: {report['count_above_average']}")