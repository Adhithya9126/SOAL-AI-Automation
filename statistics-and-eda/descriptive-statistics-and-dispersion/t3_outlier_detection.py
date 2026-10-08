"""
Task 3 - Data Validation: Outlier Detection & Mean Sensitivity
Analyzes marks: [45, 48, 50, 52, 49, 51, 47, 50, 95]
Calculates: Mean, Median, Standard Deviation.
Determines if 95 is an outlier and explains how extreme values distort the mean.
"""

import numpy as np

def analyze_outliers(data: list[float | int]) -> dict:
    arr = np.array(data)

    mean_val = round(float(np.mean(arr)), 2)
    median_val = float(np.median(arr))
    std_val = round(float(np.std(arr, ddof=1)), 2)

    # IQR Outlier Detection
    q1 = np.percentile(arr, 25)
    q3 = np.percentile(arr, 75)
    iqr = q3 - q1
    upper_bound = q3 + (1.5 * iqr)

    is_95_outlier = 95 > upper_bound

    # Compare mean without 95
    data_without_extreme = [x for x in data if x != 95]
    mean_without_extreme = round(float(np.mean(data_without_extreme)), 2)

    explanation = (
        f"The value 95 is an extreme outlier (Upper IQR Bound = {upper_bound:.1f}). "
        f"It artificially inflates the mean from {mean_without_extreme} up to {mean_val}, "
        f"whereas the median remains stable at {median_val}, accurately representing the cluster."
    )

    return {
        "mean": mean_val,
        "median": median_val,
        "std_dev": std_val,
        "upper_bound": upper_bound,
        "is_outlier": is_95_outlier,
        "explanation": explanation
    }

if __name__ == "__main__":
    marks = [45, 48, 50, 52, 49, 51, 47, 50, 95]
    stats = analyze_outliers(marks)

    print("=" * 50)
    print("             OUTLIER ANALYSIS")
    print("=" * 50)
    print(f"Data Points       : {marks}")
    print(f"Mean              : {stats['mean']}")
    print(f"Median            : {stats['median']}")
    print(f"Standard Deviation: {stats['std_dev']}")
    print(f"Upper Bound (IQR) : {stats['upper_bound']}")
    print(f"Is 95 an Outlier? : {stats['is_outlier']}")
    print("-" * 50)
    print(f"Interpretation:\n{stats['explanation']}")
    print("=" * 50)