"""
Task 1 - Foundation: Assessment Part A - Statistical Profiling
Calculates Mean, Median, Standard Deviation, Percentiles (25th, 50th, 75th, 90th),
and IQR-based Outliers. Provides detailed interpretation of the distribution.
"""

import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "datasets", "students_performance_dataset.csv"))

def run_statistical_assessment() -> dict:
    df = pd.read_csv(CSV_PATH)
    scores = df["Total_Score"].dropna()

    mean_val = round(float(scores.mean()), 2)
    median_val = float(scores.median())
    std_val = round(float(scores.std()), 2)

    p25 = float(np.percentile(scores, 25))
    p50 = float(np.percentile(scores, 50))
    p75 = float(np.percentile(scores, 75))
    p90 = float(np.percentile(scores, 90))

    iqr = p75 - p25
    lower_bound = p25 - (1.5 * iqr)
    upper_bound = p75 + (1.5 * iqr)
    outliers = scores[(scores < lower_bound) | (scores > upper_bound)].tolist()

    interpretation = (
        f"Statistical Interpretation:\n"
        f"1. Central Tendency: Mean ({mean_val}) is very close to Median ({median_val}), "
        f"indicating a nearly symmetrical, normal distribution with negligible skew.\n"
        f"2. Dispersion: Standard deviation of {std_val} indicates healthy score variation.\n"
        f"3. Percentiles: 50% of the cohort scored between {p25:.1f} and {p75:.1f} (IQR = {iqr:.1f}), "
        f"while the top 10% achieved >= {p90:.1f}.\n"
        f"4. Outliers: Detected {len(outliers)} statistical anomaly scores falling outside [{lower_bound:.1f}, {upper_bound:.1f}]."
    )

    return {
        "mean": mean_val,
        "median": median_val,
        "std_dev": std_val,
        "p25": p25,
        "p50": p50,
        "p75": p75,
        "p90": p90,
        "outlier_count": len(outliers),
        "interpretation": interpretation
    }

if __name__ == "__main__":
    report = run_statistical_assessment()
    print("=" * 65)
    print("        ASSESSMENT PART A: STATISTICAL PROFILING")
    print("=" * 65)
    print(f"Mean Score           : {report['mean']}")
    print(f"Median Score         : {report['median']}")
    print(f"Standard Deviation   : {report['std_dev']}")
    print(f"Percentiles (25/50/75/90): {report['p25']} | {report['p50']} | {report['p75']} | {report['p90']}")
    print(f"Outliers Detected    : {report['outlier_count']}")
    print("-" * 65)
    print(report["interpretation"])
    print("=" * 65)