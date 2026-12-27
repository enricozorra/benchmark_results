import re

def validate_word_constraint(text: str, N: int, quantifier: str) -> bool:
    words = re.findall(r'\b\w+\b', text.strip())
    word_count = len(words)
    
    if quantifier == "at least":
        return word_count >= N
    elif quantifier == "at most":
        return word_count <= N
    elif quantifier == "around":
        tolerance = max(1, int(N * 0.1))
        return N - tolerance <= word_count <= N + tolerance
    else:
        raise ValueError("Invalid quantifier. Must be 'at least', 'at most', or 'around'.")