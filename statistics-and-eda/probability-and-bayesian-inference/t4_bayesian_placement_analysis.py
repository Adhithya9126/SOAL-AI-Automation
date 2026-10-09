"""
Task 4 - Daily Challenge: Bayesian Placement Inference
Historical Data:
- P(Placed) = 0.60
- P(Internship | Placed) = 0.80
- P(Internship | Not Placed) = 0.30

Question: If a student has completed an internship, does that automatically 
mean they are likely to be placed?
Reason mathematically using Bayes' Theorem.
"""

def bayesian_placement_reasoning() -> dict:
    p_placed = 0.60
    p_not_placed = 1.0 - p_placed  # 0.40

    p_intern_given_placed = 0.80
    p_intern_given_not_placed = 0.30

    # Total Probability of doing an Internship
    p_internship = (p_intern_given_placed * p_placed) + (p_intern_given_not_placed * p_not_placed)

    # Posterior Probability by Bayes' Theorem: P(Placed | Internship)
    p_placed_given_internship = (p_intern_given_placed * p_placed) / p_internship

    reasoning = (
        f"Mathematical Proof via Bayes' Theorem:\n"
        f"1. Prior placement probability P(Placed) = {p_placed * 100:.1f}%\n"
        f"2. Total likelihood of internship P(Internship) = {p_internship:.4f} ({p_internship * 100:.1f}%)\n"
        f"3. Posterior placement probability P(Placed | Internship) = ({p_intern_given_placed} * {p_placed}) / {p_internship:.2f} = {p_placed_given_internship:.4f} ({p_placed_given_internship * 100:.1f}%)\n\n"
        f"Conclusion: Yes, an internship significantly increases placement likelihood from 60.0% to 80.0%. "
        f"However, it is NOT guaranteed (there remains a 20.0% probability of non-placement due to other factors like backlogs or technical score)."
    )

    return {
        "P(Internship)": round(p_internship, 4),
        "P(Placed|Internship)": round(p_placed_given_internship, 4),
        "reasoning": reasoning
    }

if __name__ == "__main__":
    analysis = bayesian_placement_reasoning()
    print("=" * 65)
    print("           BAYESIAN PLACEMENT PREDICTION INFERENCE")
    print("=" * 65)
    print(f"Total P(Internship)          : {analysis['P(Internship)']:.4f}")
    print(f"Posterior P(Placed|Internship): {analysis['P(Placed|Internship)']:.4f}")
    print("-" * 65)
    print(analysis["reasoning"])
    print("=" * 65)