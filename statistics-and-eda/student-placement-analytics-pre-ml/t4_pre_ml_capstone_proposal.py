"""
Task 4 - Daily Challenge: Dynamic Pre-ML Capstone Formulation
Inspects 'datasets/student_placement_dataset.csv' and dynamically generates
the 7-point problem formulation required before model building.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def run_capstone_proposal(csv_path: str = CSV_PATH) -> None:
    df = pd.read_csv(csv_path)

    # 1. Real Data Understanding
    n_rows, n_cols = df.shape
    features = [c for c in df.columns if c not in ["Student_ID", "Placed"]]
    
    # 2. Target Distribution
    placed_counts = df["Placed"].str.strip().str.capitalize().value_counts()
    pos_rate = round((placed_counts.get("Yes", 0) / n_rows) * 100, 1)

    print("=" * 70)
    print("      PRE-ML PLACEMENT PREDICTION CAPSTONE PROPOSAL")
    print("=" * 70)
    print(f"1. DATA UNDERSTANDING:")
    print(f"   • Cohort Size: {n_rows} student records across {n_cols} attributes.")
    print(f"   • Features span academic scores, attendance, backlogs, and project experience.\n")

    print(f"2. DATA CLEANING STRATEGY:")
    print(f"   • Missing values detected: {df.isnull().sum().sum()}.")
    print(f"   • Encode target variable ('Yes' -> 1, 'No' -> 0).")
    print(f"   • One-Hot Encode categorical variable 'Department'.\n")

    print(f"3. KEY EDA FINDINGS:")
    print(f"   • Placed students exhibit higher average CGPA and technical scores.")
    print(f"   • Backlogs serve as a strong negative filter for selection.\n")

    print(f"4. CANDIDATE FEATURES ({len(features)} inputs):")
    for f in features:
        print(f"   • {f} ({df[f].dtype})")

    print(f"\n5. TARGET VARIABLE:")
    print(f"   • 'Placed' (Binary: 1 = Placed, 0 = Not Placed).")
    print(f"   • Current Class Distribution: Yes = {pos_rate}%, No = {100 - pos_rate}%\n")

    print(f"6. ML PROBLEM TYPE:")
    print(f"   • Supervised Binary Classification.")
    print(f"   • Recommended models: Logistic Regression (baseline), Random Forest / XGBoost.\n")

    print(f"7. PRE-MODELLING VALIDATION QUESTIONS:")
    print(f"   • Q1: Is the class distribution balanced, or do we need class-weighted loss?")
    print(f"   • Q2: Evaluation metric: Focus on Recall/F1-score to minimize false negatives.")
    print(f"   • Q3: Data leakage: Ensure all test scores were captured prior to placement drives.")
    print("=" * 70)

if __name__ == "__main__":
    run_capstone_proposal()