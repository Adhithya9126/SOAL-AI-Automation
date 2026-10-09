"""
Task 1 - Foundation: Basic Probability & Set Operations
Total students = 60
- 35 know Python
- 25 know SQL
- 15 know both Python and SQL

Calculates:
1. P(Python)
2. P(SQL)
3. P(Python and SQL)
4. P(Python and NOT SQL)
"""

def calculate_basic_probabilities() -> dict:
    total_students = 60
    python_count = 35
    sql_count = 25
    both_count = 15

    # Students knowing Python exclusively
    python_only_count = python_count - both_count

    p_python = round(python_count / total_students, 4)
    p_sql = round(sql_count / total_students, 4)
    p_both = round(both_count / total_students, 4)
    p_python_only = round(python_only_count / total_students, 4)

    return {
        "P(Python)": p_python,
        "P(SQL)": p_sql,
        "P(Both)": p_both,
        "P(Python_not_SQL)": p_python_only
    }

if __name__ == "__main__":
    probs = calculate_basic_probabilities()
    print("=" * 50)
    print("            BASIC PROBABILITY METRICS")
    print("=" * 50)
    print(f"1. P(Python)             : {probs['P(Python)']:.4f} ({probs['P(Python)'] * 100:.2f}%)")
    print(f"2. P(SQL)                : {probs['P(SQL)']:.4f} ({probs['P(SQL)'] * 100:.2f}%)")
    print(f"3. P(Both Python & SQL)  : {probs['P(Both)']:.4f} ({probs['P(Both)'] * 100:.2f}%)")
    print(f"4. P(Python but NOT SQL) : {probs['P(Python_not_SQL)']:.4f} ({probs['P(Python_not_SQL)'] * 100:.2f}%)")
    print("=" * 50)