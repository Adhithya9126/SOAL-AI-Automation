"""
Task 1 - Foundation: Number Analyzer
Take 10 numbers, calculate largest, smallest, and average.
"""

def analyze_numbers(numbers: list[float]) -> dict:
    if not numbers:
        raise ValueError("The numbers list cannot be empty.")
    
    return {
        "largest": max(numbers),
        "smallest": min(numbers),
        "average": round(sum(numbers) / len(numbers), 2)
    }

if __name__ == "__main__":
    sample_numbers = [12, 45, 7, 89, 23, 56, 91, 34, 18, 67]
    stats = analyze_numbers(sample_numbers)
    
    print(f"Numbers : {sample_numbers}")
    print(f"Largest : {stats['largest']}")
    print(f"Smallest: {stats['smallest']}")
    print(f"Average : {stats['average']}")