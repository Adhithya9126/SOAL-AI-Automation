"""
Task 2 - Function Challenge: Department Performance & Placement Metrics
Calculates:
- Department-wise student headcount
- Average CGPA by department
- Average aptitude score & technical score
- Overall cohort placement percentage
- Top 10 students based on a multi-factor composite index
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def analyze_performance_and_placement() -> dict:
    df = pd.read_csv(CSV_PATH)

    # 1. Department headcount
    dept_headcount = df["Department"].value_counts().to_dict()

    # 2. Average CGPA by Department
    dept_cgpa = df.groupby("Department")["CGPA"].mean().round(2).to_dict()

    # 3. Overall test averages
    avg_aptitude = round(df["Aptitude_Score"].mean(), 2)
    avg_technical = round(df["Technical_Score"].mean(), 2)

    # 4. Placement Percentage
    placement_pct = round((df["Placed"].str.strip().str.lower() == "yes").mean() * 100, 2)

    # 5. Composite Performance Index: 30% CGPA, 35% Tech, 20% Aptitude, 15% Comm
    df["Composite_Index"] = (
        (df["CGPA"] * 10 * 0.30) +
        (df["Technical_Score"] * 0.35) +
        (df["Aptitude_Score"] * 0.20) +
        (df["Communication_Score"] * 0.15)
    ).round(2)

    top_10 = df.sort_values(by="Composite_Index", ascending=False).head(10)[
        ["Student_ID", "Department", "CGPA", "Technical_Score", "Composite_Index", "Placed"]
    ]

    return {
        "dept_headcount": dept_headcount,
        "dept_cgpa": dept_cgpa,
        "avg_aptitude": avg_aptitude,
        "avg_technical": avg_technical,
        "placement_pct": placement_pct,
        "top_10_students": top_10
    }

if __name__ == "__main__":
    metrics = analyze_performance_and_placement()
    print("=" * 65)
    print("          DEPARTMENT PERFORMANCE & PLACEMENT ANALYTICS")
    print("=" * 65)
    print(f"Overall Cohort Placement Rate: {metrics['placement_pct']}%")
    print(f"Cohort Average Aptitude Score: {metrics['avg_aptitude']}")
    print(f"Cohort Average Technical Score: {metrics['avg_technical']}\n")

    print("Department Headcount & Average CGPA:")
    for dept, count in metrics["dept_headcount"].items():
        print(f"  • {dept:<12}: {count:>2} students | Avg CGPA: {metrics['dept_cgpa'][dept]}")

    print("\nTop 10 Students by Weighted Composite Index:")
    print(metrics["top_10_students"].to_string(index=False))
    print("=" * 65)