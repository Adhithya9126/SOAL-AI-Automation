"""
Task 3 - Data Validation: Fraud Detection & Imbalanced Classification
Out of 10,000 transactions:
- 100 are fraudulent (1%)
- 9,900 are genuine (99%)
- Model flags 90 fraudulent transactions (True Positives = 90)
- Model incorrectly flags 500 genuine transactions (False Positives = 500)

Calculates:
- Probability of fraud (Base Rate)
- False Positive Rate (FPR)
- Precision of flagged transactions
Explains why probability/accuracy alone is misleading for AI evaluation.
"""

def evaluate_fraud_detection() -> dict:
    total_transactions = 10000
    actual_fraud = 100
    actual_genuine = 9900

    tp = 90   # Detected fraud
    fn = 10   # Missed fraud
    fp = 500  # Incorrectly flagged genuine
    tn = actual_genuine - fp  # 9400

    p_fraud = round(actual_fraud / total_transactions, 4)
    fpr = round(fp / (fp + tn), 4)
    precision = round(tp / (tp + fp), 4)
    accuracy = round((tp + tn) / total_transactions, 4)

    explanation = (
        f"Why Probability Alone Is Deceptive:\n"
        f"1. Base Rate Fallacy: Overall accuracy is very high ({accuracy * 100:.2f}%), but precision is only {precision * 100:.2f}%.\n"
        f"2. For every 100 flagged transactions, roughly 85 are false alarms.\n"
        f"3. In severe class imbalance, metrics like Precision, Recall, and PR-AUC are far more informative than simple probability."
    )

    return {
        "P(Fraud)": p_fraud,
        "False_Positive_Rate": fpr,
        "Precision": precision,
        "Accuracy": accuracy,
        "explanation": explanation
    }

if __name__ == "__main__":
    report = evaluate_fraud_detection()
    print("=" * 60)
    print("             FRAUD DETECTION PROBABILITY METRICS")
    print("=" * 60)
    print(f"Base Rate P(Fraud)   : {report['P(Fraud)']:.4f} ({report['P(Fraud)'] * 100:.2f}%)")
    print(f"False Positive Rate  : {report['False_Positive_Rate']:.4f} ({report['False_Positive_Rate'] * 100:.2f}%)")
    print(f"Precision            : {report['Precision']:.4f} ({report['Precision'] * 100:.2f}%)")
    print(f"Overall Accuracy     : {report['Accuracy']:.4f} ({report['Accuracy'] * 100:.2f}%)")
    print("-" * 60)
    print(report["explanation"])
    print("=" * 60)