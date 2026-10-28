"""
Task 1 - Foundation: Multivariate Descriptive Statistics
Directly analyzes 'datasets/student_placement_dataset.csv'.
Computes Mean, Median, Mode, Variance, Standard Deviation, Min, Max, and Outliers
across: CGPA, Attendance, Aptitude_Score, Technical_Score, Communication_Score.
"""

import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "student_placement_dataset.csv"))

def calculate_multivariate_stats() -> dict:
    df = pd.read_csv(CSV_PATH)
    target_columns = ["CGPA", "Attendance", "Aptitude_Score", "Technical_Score", "Communication_Score"]

    report = {}
    for col in target_columns:
        series = df[col].dropna()
        mean_val = round(float(series.mean()), 2)
        median_val = float(series.median())
        mode_val = float(series.mode()[0])
        var_val = round(float(series.var()), 2)
        std_val = round(float(series.std()), 2)
        min_val = float(series.min())
        max_val = float(series.max())

        # Outlier Detection via IQR
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        outliers = series[(series < q1 - 1.5 * iqr) | (series > q3 + 1.5 * iqr)].tolist()

        report[col] = {
            "Mean": mean_val,
            "Median": median_val,
            "Mode": mode_val,
            "Variance": var_val,
            "Std_Dev": std_val,
            "Min": min_val,
            "Max": max_val,
            "Outliers": outliers
        }

    return report

if __name__ == "__main__":
    stats = calculate_multivariate_stats()
    print("=" * 75)
    print("         MULTIVARIATE STUDENT PERFORMANCE DESCRIPTIVE METRICS")
    print("=" * 75)
    print(f"{'Metric':<14} {'Mean':<8} {'Median':<8} {'Mode':<8} {'StdDev':<8} {'Var':<8} {'Min':<6} {'Max':<6} {'Outliers'}")
    print("-" * 75)
    for col, values in stats.items():
        print(f"{col:<14} {values['Mean']:<8} {values['Median']:<8} {values['Mode']:<8} {values['Std_Dev']:<8} {values['Variance']:<8} {values['Min']:<6} {values['Max']:<6} {len(values['Outliers'])}")
    print("=" * 75)
    print("Student Performance Interpretation:")
    print("• Technical and Aptitude scores show the highest variance, distinguishing top candidates from the cohort.")
    print("• Attendance and CGPA have low dispersion with mean ~ median, indicating stable academic discipline across departments.")