"""
Task 3 - Data Validation: Compound Boolean Probabilities (AND, OR, NOT)
Formulates and computes joint placement probabilities using set logic:
- AND: P(Placed | CGPA >= 7.5 AND Technical >= 70)
- OR:  P(Placed | Internships >= 1 OR Projects >= 2)
- NOT: P(Placed | NOT (Backlogs > 0))
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def calculate_compound_probabilities() -> dict:
    df = pd.read_csv(CSV_PATH)
    is_placed = df["Placed"].astype(str).str.strip().str.lower() == "yes"

    # 1. AND Condition: Strong academic & technical foundation
    cond_and = (df["CGPA"] >= 7.5) & (df["Technical_Score"] >= 70)
    p_and = round(is_placed[cond_and].mean(), 4)

    # 2. OR Condition: Practical proof-of-work (internship OR substantial projects)
    cond_or = (df["Internships"] >= 1) | (df["Projects"] >= 2)
    p_or = round(is_placed[cond_or].mean(), 4)

    # 3. NOT Condition: Clean academic record (NO active backlogs)
    cond_not = ~(df["Backlogs"] > 0)
    p_not = round(is_placed[cond_not].mean(), 4)

    return {
        "P(Placed | CGPA >= 7.5 AND Tech >= 70)": p_and,
        "P(Placed | Intern >= 1 OR Projects >= 2)": p_or,
        "P(Placed | NOT Backlogs)": p_not
    }

if __name__ == "__main__":
    compound = calculate_compound_probabilities()
    print("=" * 65)
    print("          COMPOUND BOOLEAN PLACEMENT PROBABILITY ANALYSIS")
    print("=" * 65)
    print(f"1. Joint AND Rule (CGPA >= 7.5 AND Tech >= 70)    : {compound['P(Placed | CGPA >= 7.5 AND Tech >= 70)'] * 100:.2f}%")
    print(f"2. Disjoint OR Rule (Intern >= 1 OR Projects >= 2) : {compound['P(Placed | Intern >= 1 OR Projects >= 2)'] * 100:.2f}%")
    print(f"3. Negation NOT Rule (NOT Having Active Backlogs)  : {compound['P(Placed | NOT Backlogs)'] * 100:.2f}%")
    print("=" * 65)