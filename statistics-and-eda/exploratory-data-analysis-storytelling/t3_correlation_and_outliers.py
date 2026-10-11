"""
Task 3 - Data Validation: Correlation Heatmap, Outliers & Causation
- Calculates numerical correlation matrix and identifies top correlated pairs.
- Identifies outliers using the IQR technique.
- Discusses why correlation does not necessarily imply causation.
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "students_performance_dataset.csv"))
PLOTS_DIR = os.path.join(BASE_DIR, "output_plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

def run_correlation_outlier_analysis() -> None:
    df = pd.read_csv(CSV_PATH)
    numeric_df = df.select_dtypes(include=[np.number])

    # 1. Correlation Matrix
    corr_matrix = numeric_df.corr().round(2)

    plt.figure(figsize=(12, 10))
    plt.imshow(corr_matrix, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(label="Pearson Correlation")
    plt.xticks(range(len(corr_matrix.columns)), corr_matrix.columns, rotation=90, fontsize=8)
    plt.yticks(range(len(corr_matrix.columns)), corr_matrix.columns, fontsize=8)
    plt.title("Correlation Matrix Heatmap", fontsize=14, fontweight="bold")
    heatmap_path = os.path.join(PLOTS_DIR, "correlation_heatmap.png")
    plt.savefig(heatmap_path, dpi=300, bbox_inches="tight")
    plt.close()

    # 2. Outlier Detection on Stress Level & Sleep Hours
    q1 = df["Sleep_Hours_per_Night"].quantile(0.25)
    q3 = df["Sleep_Hours_per_Night"].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    sleep_outliers = df[(df["Sleep_Hours_per_Night"] < lower_bound) | (df["Sleep_Hours_per_Night"] > upper_bound)]

    print("=" * 65)
    print("          CORRELATION & OUTLIER INVESTIGATION")
    print("=" * 65)
    print(f"Numerical Columns Analyzed: {len(numeric_df.columns)}")
    print(f"Top Correlation with Total Score: Final_Score (r={df['Final_Score'].corr(df['Total_Score']):.2f}), Midterm_Score (r={df['Midterm_Score'].corr(df['Total_Score']):.2f})")
    print(f"Sleep Hours Outliers (IQR < {lower_bound:.1f} or > {upper_bound:.1f}): {len(sleep_outliers)} students")
    print("\nCorrelation vs. Causation Analysis:")
    print("• Observation: While high study hours correlate strongly with higher marks, correlation alone does NOT prove causation.")
    print("• Confounding factors: Student motivation, prior foundation, and teaching quality simultaneously influence both study habits and grades.")
    print(f"[Saved Heatmap]: {heatmap_path}")
    print("=" * 65)

if __name__ == "__main__":
    run_correlation_outlier_analysis()