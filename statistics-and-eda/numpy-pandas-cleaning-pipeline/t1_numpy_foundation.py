"""
Task 1 - Foundation: NumPy Array Operations
Creates an array of 10 student marks and computes:
- Mean, Median, Maximum, Minimum, Standard Deviation
- Elements strictly above the mean (boolean masking)
- Reshapes the 1D array into a 2D matrix (2x5)
"""

import numpy as np

def run_numpy_foundation() -> dict:
    # 10 student marks
    marks = np.array([78, 85, 92, 65, 88, 74, 91, 58, 83, 79])

    mean_val = round(float(np.mean(marks)), 2)
    median_val = float(np.median(marks))
    max_val = int(np.max(marks))
    min_val = int(np.min(marks))
    std_val = round(float(np.std(marks)), 2)

    # Boolean masking: filter marks > mean
    above_average = marks[marks > mean_val]

    # Reshape 1D array of 10 into 2D (2 rows, 5 columns)
    matrix_2d = marks.reshape(2, 5)

    return {
        "original_array": marks,
        "mean": mean_val,
        "median": median_val,
        "maximum": max_val,
        "minimum": min_val,
        "std_dev": std_val,
        "above_average": above_average,
        "matrix_2d": matrix_2d
    }

if __name__ == "__main__":
    res = run_numpy_foundation()
    print("=" * 50)
    print("              NUMPY FOUNDATION STATS")
    print("=" * 50)
    print(f"Original Array    : {res['original_array']}")
    print(f"Mean              : {res['mean']}")
    print(f"Median            : {res['median']}")
    print(f"Maximum           : {res['maximum']}")
    print(f"Minimum           : {res['minimum']}")
    print(f"Standard Deviation: {res['std_dev']}")
    print(f"Scores > Average  : {res['above_average']}")
    print("-" * 50)
    print("Reshaped 2D Matrix (2x5):\n", res["matrix_2d"])
    print("=" * 50)