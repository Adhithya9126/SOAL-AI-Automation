"""
Task 1 - Foundation: Text Analyzer
Analyzes total words, unique words, and occurrences of a specific word.
"""

import re

def analyze_text(sentence: str, target_word: str = "Python") -> dict:
    if not sentence.strip():
        return {"total_words": 0, "unique_words": 0, f"{target_word.lower()}_count": 0}

    # Extract words (removes trailing punctuation)
    words = re.findall(r"\b\w+\b", sentence)
    
    total_words = len(words)
    # Case-insensitive unique words count
    unique_words = len(set(word.lower() for word in words))
    
    # Target word count (case-insensitive)
    target_count = sum(1 for word in words if word.lower() == target_word.lower())

    return {
        "total_words": total_words,
        "unique_words": unique_words,
        f"{target_word.lower()}_count": target_count
    }

if __name__ == "__main__":
    sample_text = "Python is easy and Python is powerful"
    stats = analyze_text(sample_text, target_word="Python")
    
    print(f"Input: \"{sample_text}\"")
    print(f"Total words: {stats['total_words']}")
    print(f"Unique words: {stats['unique_words']}")
    print(f"Python count: {stats['python_count']}")