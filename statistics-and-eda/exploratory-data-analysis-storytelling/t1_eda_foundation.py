"""
Task 1 - Foundation: EDA Profiling & Distribution Visualizations
Loads the official 5,000-row student dataset from datasets/ and computes:
- Dataset shape, column dtypes, missing values
- Descriptive statistics
- Categorical cardinality
- Generates: Histogram of Total Marks & Department distribution bar chart.
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Headless backend for script execution
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "students_performance_dataset.csv"))
PLOTS_DIR = os.path.join(BASE_DIR, "output_plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

def run_eda_foundation() -> None:
    df = pd.read_csv(CSV_PATH)

    print("=" * 60)
    print("               DATASET PROFILE OVERVIEW")
    print("=" * 60)
    print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")
    print("Missing Values per Column:\n", df.isnull().sum()[df.isnull().sum() > 0])
    print("\nCategorical Columns Cardinality:")
    for col in df.select_dtypes(include=["object"]).columns:
        print(f"  • {col:<25}: {df[col].nunique()} unique categories")

    # 1. Histogram of Marks
    plt.figure(figsize=(8, 5))
    plt.hist(df["Total_Score"].dropna(), bins=25, color="#2b5c8f", edgecolor="black", alpha=0.8)
    plt.title("Distribution of Total Student Scores", fontsize=13, fontweight="bold")
    plt.xlabel("Total Score")
    plt.ylabel("Number of Students")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    hist_path = os.path.join(PLOTS_DIR, "total_score_distribution.png")
    plt.savefig(hist_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"\n[Saved Chart]: {hist_path}")

    # 2. Bar Chart of Departments
    plt.figure(figsize=(9, 5))
    dept_counts = df["Department"].value_counts()
    plt.bar(dept_counts.index, dept_counts.values, color="#388e3c", edgecolor="black", alpha=0.85)
    plt.title("Student Enrollment by Department", fontsize=13, fontweight="bold")
    plt.xlabel("Department")
    plt.ylabel("Student Count")
    plt.xticks(rotation=20)
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    bar_path = os.path.join(PLOTS_DIR, "department_distribution.png")
    plt.savefig(bar_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[Saved Chart]: {bar_path}")
    print("=" * 60)

if __name__ == "__main__":
    run_eda_foundation()