"""
Task 2 - Function Challenge: Pandas Student Analysis
Creates a structured DataFrame and performs:
- Attendance filtering (> 75%)
- Subject filtering (Python > 80)
- Department-wise average marks aggregation
- Total marks calculation and sorting
- Extraction of Top 5 students
"""

import pandas as pd

def run_pandas_student_analysis() -> dict:
    data = {
        "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108],
        "Department": ["AI", "Data", "AI", "HR", "Data", "AI", "Web", "Data"],
        "Attendance": [88, 92, 72, 84, 95, 78, 68, 89],
        "Python": [85, 90, 65, 72, 94, 82, 60, 88],
        "SQL": [78, 88, 70, 60, 92, 82, 55, 76],
        "Aptitude": [72, 68, 80, 75, 85, 65, 70, 90]
    }
    df = pd.DataFrame(data)

    # 1. Filter attendance > 75%
    high_attendance = df[df["Attendance"] > 75]

    # 2. Filter Python > 80
    high_python = df[df["Python"] > 80]

    # 3. Department-wise average marks
    dept_averages = df.groupby("Department")[["Python", "SQL", "Aptitude"]].mean().round(2)

    # 4. Total marks & Sort
    df["Total_Marks"] = df["Python"] + df["SQL"] + df["Aptitude"]
    sorted_df = df.sort_values(by="Total_Marks", ascending=False)

    # 5. Top 5 students
    top_5 = sorted_df.head(5)

    return {
        "full_df": df,
        "high_attendance_count": len(high_attendance),
        "high_python_count": len(high_python),
        "dept_averages": dept_averages,
        "top_5": top_5[["Student_ID", "Department", "Total_Marks"]]
    }

if __name__ == "__main__":
    report = run_pandas_student_analysis()
    print("=" * 55)
    print("          PANDAS STUDENT PERFORMANCE ANALYSIS")
    print("=" * 55)
    print(f"Students with Attendance > 75% : {report['high_attendance_count']}")
    print(f"Students with Python > 80      : {report['high_python_count']}")
    print("\nDepartment-Wise Average Marks:")
    print(report["dept_averages"])
    print("\nTop 5 Students by Total Marks:")
    print(report["top_5"].to_string(index=False))
    print("=" * 55)