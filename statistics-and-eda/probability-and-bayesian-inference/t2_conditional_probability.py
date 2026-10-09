"""
Task 2 - Function Challenge: Conditional Probability in Placement
Dataset = 100 students:
- 70 completed an internship
- 50 placed
- 40 completed an internship and placed

Calculates:
- P(Placed)
- P(Placed | Internship)
- P(Internship | Placed)
Explains the mathematical and practical difference between them.
"""

def calculate_conditional_probabilities() -> dict:
    total = 100
    n_internship = 70
    n_placed = 50
    n_both = 40

    p_placed = round(n_placed / total, 4)
    p_placed_given_internship = round(n_both / n_internship, 4)
    p_internship_given_placed = round(n_both / n_placed, 4)

    explanation = (
        "Difference Explanation:\n"
        f"- P(Placed | Internship) = {p_placed_given_internship * 100:.2f}% is a Predictive Probability: "
        "Given that a student completes an internship, what is their chance of getting placed?\n"
        f"- P(Internship | Placed) = {p_internship_given_placed * 100:.2f}% is a Diagnostic Probability: "
        "Given that a student is already placed, what is the probability they had done an internship?\n"
        "They represent reverse causal directions and conditioning spaces."
    )

    return {
        "P(Placed)": p_placed,
        "P(Placed|Internship)": p_placed_given_internship,
        "P(Internship|Placed)": p_internship_given_placed,
        "explanation": explanation
    }

if __name__ == "__main__":
    results = calculate_conditional_probabilities()
    print("=" * 60)
    print("           CONDITIONAL PROBABILITY ANALYSIS")
    print("=" * 60)
    print(f"P(Placed)              : {results['P(Placed)']:.4f} ({results['P(Placed)'] * 100:.1f}%)")
    print(f"P(Placed | Internship) : {results['P(Placed|Internship)']:.4f} ({results['P(Placed|Internship)'] * 100:.2f}%)")
    print(f"P(Internship | Placed) : {results['P(Internship|Placed)']:.4f} ({results['P(Internship|Placed)'] * 100:.1f}%)")
    print("-" * 60)
    print(results["explanation"])
    print("=" * 60)