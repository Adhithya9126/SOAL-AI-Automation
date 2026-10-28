"""
Task 2 - Function Challenge: Marginal & Conditional Placement Probabilities
Computes:
- P(Placed)
- P(Not Placed)
- P(Placed | Internship >= 1)
- P(Placed | CGPA >= 7.5)
- P(Placed | Technical Score >= 70)
- P(Placed | Projects >= 2)
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def calculate_placement_probabilities() -> dict:
    df = pd.read_csv(CSV_PATH)
    is_placed = df["Placed"].astype(str).str.strip().str.lower() == "yes"

    total = len(df)
    p_placed = round(is_placed.sum() / total, 4)
    p_not_placed = round(1.0 - p_placed, 4)

    # Condition 1: Internships >= 1
    cond_intern = df["Internships"] >= 1
    p_given_intern = round(is_placed[cond_intern].mean(), 4) if cond_intern.sum() > 0 else 0.0

    # Condition 2: CGPA >= 7.5
    cond_cgpa = df["CGPA"] >= 7.5
    p_given_cgpa = round(is_placed[cond_cgpa].mean(), 4) if cond_cgpa.sum() > 0 else 0.0

    # Condition 3: Technical Score >= 70
    cond_tech = df["Technical_Score"] >= 70
    p_given_tech = round(is_placed[cond_tech].mean(), 4) if cond_tech.sum() > 0 else 0.0

    # Condition 4: Projects >= 2
    cond_proj = df["Projects"] >= 2
    p_given_proj = round(is_placed[cond_proj].mean(), 4) if cond_proj.sum() > 0 else 0.0

    return {
        "P(Placed)": p_placed,
        "P(Not Placed)": p_not_placed,
        "P(Placed | Internships >= 1)": p_given_intern,
        "P(Placed | CGPA >= 7.5)": p_given_cgpa,
        "P(Placed | Technical >= 70)": p_given_tech,
        "P(Placed | Projects >= 2)": p_given_proj
    }

if __name__ == "__main__":
    probs = calculate_placement_probabilities()
    print("=" * 60)
    print("         MARGINAL & CONDITIONAL PLACEMENT PROBABILITIES")
    print("=" * 60)
    print(f"Base Placement Probability P(Placed)        : {probs['P(Placed)'] * 100:.2f}%")
    print(f"Base Non-Placement Probability P(Not Placed): {probs['P(Not Placed)'] * 100:.2f}%\n")
    print("Conditional Placement Probabilities:")
    print(f"• P(Placed | Internships >= 1)              : {probs['P(Placed | Internships >= 1)'] * 100:.2f}%")
    print(f"• P(Placed | CGPA >= 7.5)                   : {probs['P(Placed | CGPA >= 7.5)'] * 100:.2f}%")
    print(f"• P(Placed | Technical >= 70)               : {probs['P(Placed | Technical >= 70)'] * 100:.2f}%")
    print(f"• P(Placed | Projects >= 2)                 : {probs['P(Placed | Projects >= 2)'] * 100:.2f}%")
    print("=" * 60)