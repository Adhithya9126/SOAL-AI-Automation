"""
Task 4 - Daily Challenge: Dispersion Analysis (Class A vs Class B)
Critiques the statement:
"Class A and Class B both have an average aptitude score of 70. Therefore, student performance is similar."
"""

import numpy as np

def evaluate_class_comparison() -> dict:
    class_a = np.array([68, 69, 70, 71, 72])
    class_b = np.array([40, 55, 70, 85, 100])

    stats = {
        "class_a": {
            "mean": float(np.mean(class_a)),
            "std_dev": round(float(np.std(class_a, ddof=1)), 2),
            "variance": round(float(np.var(class_a, ddof=1)), 2),
            "range": int(np.ptp(class_a))
        },
        "class_b": {
            "mean": float(np.mean(class_b)),
            "std_dev": round(float(np.std(class_b, ddof=1)), 2),
            "variance": round(float(np.var(class_b, ddof=1)), 2),
            "range": int(np.ptp(class_b))
        }
    }

    verdict = (
        "The statement is NOT reasonable. While both classes have an identical mean of 70, "
        f"Class A is tightly clustered around the mean (Std Dev = {stats['class_a']['std_dev']}, Range = {stats['class_a']['range']}), "
        f"whereas Class B exhibits severe dispersion (Std Dev = {stats['class_b']['std_dev']}, Range = {stats['class_b']['range']}). "
        "Comparing only the mean conceals critical risk: Class B contains both failing and topper students."
    )

    return stats, verdict

if __name__ == "__main__":
    metrics, critique = evaluate_class_comparison()
    print("=" * 55)
    print("       CLASS A VS CLASS B DISPERSION ANALYSIS")
    print("=" * 55)
    print(f"Metric              Class A         Class B")
    print(f"-------------------------------------------------------")
    print(f"Mean              : {metrics['class_a']['mean']:<15} {metrics['class_b']['mean']}")
    print(f"Std Deviation     : {metrics['class_a']['std_dev']:<15} {metrics['class_b']['std_dev']}")
    print(f"Variance          : {metrics['class_a']['variance']:<15} {metrics['class_b']['variance']}")
    print(f"Range             : {metrics['class_a']['range']:<15} {metrics['class_b']['range']}")
    print("=" * 55)
    print(f"Verdict:\n{critique}")
    print("=" * 55)