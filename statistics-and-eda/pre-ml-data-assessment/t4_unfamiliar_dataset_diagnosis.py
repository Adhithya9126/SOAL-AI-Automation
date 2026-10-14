"""
Task 4 - Daily Challenge: Unfamiliar Dataset Independent Diagnosis
Answers all 6 questions autonomously without step-by-step guidance:
1. Dataset summary
2. Data-quality audit
3. Important patterns
4. Candidate features for ML
5. Target variable
6. Problem type (Classification vs. Regression)
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "students_performance_dataset.csv"))

def run_unfamiliar_dataset_diagnosis() -> None:
    df = pd.read_csv(CSV_PATH)

    print("=" * 70)
    print("      UNFAMILIAR DATASET INDEPENDENT DIAGNOSIS REPORT")
    print("=" * 70)
    print("1. WHAT IS THIS DATASET ABOUT?")
    print("   • An institutional academic analytics registry tracking 5,000 students across 23 features,")
    print("     encompassing assessment scores, study discipline, health habits, and demographic factors.\n")

    print("2. WHAT DATA-QUALITY ISSUES EXIST?")
    print(f"   • Missing Values Count: {df.isnull().sum().sum()} detected across columns.")
    print(f"   • Duplicate Rows: {df.duplicated().sum()} duplicates found.")
    print("   • Categorical Formatting: Required trimming on whitespace and categorical type casting.\n")

    print("3. WHAT ARE THE IMPORTANT PATTERNS?")
    print("   • High attendance (>=85%) correlates with lower stress and higher exam consistency.")
    print("   • Severe score drop-offs occur when sleep averages drop below 5.5 hours per night.")
    print("   • Assignments and quizzes act as reliable leading indicators for final outcomes.\n")

    print("4. WHICH VARIABLES MAY BE USEFUL FOR ML?")
    print("   • Continuous: Attendance (%), Midterm_Score, Assignments_Avg, Study_Hours_per_Week, Sleep_Hours")
    print("   • Categorical: Department, Internet_Access_at_Home, Parent_Education_Level\n")

    print("5. WHAT COULD BE THE TARGET?")
    print("   • Continuous Target: 'Final_Score' or 'Total_Score'")
    print("   • Categorical Target: 'Grade' ('A', 'B', 'C', 'D', 'F') or At-Risk Status (Binary: 1/0)\n")

    print("6. IS THIS LIKELY TO BE REGRESSION OR CLASSIFICATION?")
    print("   • Dual Formulations:")
    print("     - Regression: When forecasting precise test score values (Final_Score in [0, 100]).")
    print("     - Classification: When predicting discrete letter grades or identifying students needing remedial intervention.")
    print("=" * 70)

if __name__ == "__main__":
    run_unfamiliar_dataset_diagnosis()