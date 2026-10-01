"""
Task 2 - Function Challenge: Second Largest
Find the second largest unique number without using sort().
"""

def find_second_largest(numbers: list[int | float]) -> int | float | None:
    unique_numbers = set(numbers)
    if len(unique_numbers) < 2:
        return None

    first = float("-inf")
    second = float("-inf")

    for num in unique_numbers:
        if num > first:
            second = first
            first = num
        elif num > second:
            second = num

    return second

if __name__ == "__main__":
    data = [10, 45, 23, 89, 45, 12]
    result = find_second_largest(data)
    print(f"Input: {data}")
    print(f"Second Largest: {result}")