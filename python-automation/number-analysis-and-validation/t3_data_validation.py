"""
Task 3 - Data Validation: Age & Student Record Validation
"""

def validate_age(age: int) -> str:
    """Rules: Age must be an integer between 1 and 100."""
    if isinstance(age, int) and 1 <= age <= 100:
        return "Valid"
    return "Invalid"


def validate_student(name: str, age: int, mark: float | int) -> dict:
    """Validates student name, age, and marks."""
    errors = []

    if not isinstance(name, str) or not name.strip():
        errors.append("Name must be a non-empty string.")
    elif not all(c.isalpha() or c.isspace() for c in name):
        errors.append("Name must contain only alphabets and spaces.")

    if validate_age(age) == "Invalid":
        errors.append("Age must be an integer between 1 and 100.")

    if not isinstance(mark, (int, float)) or not (0 <= mark <= 100):
        errors.append("Mark must be a numeric value between 0 and 100.")

    return {
        "status": "Valid" if not errors else "Invalid",
        "errors": errors
    }

if __name__ == "__main__":
    print("validate_age(25) :", validate_age(25))
    print("validate_age(105):", validate_age(105))
    
    res1 = validate_student("Adhithya", 20, 88.5)
    print("Student 1:", res1)

    res2 = validate_student("John123", 105, -5)
    print("Student 2:", res2)