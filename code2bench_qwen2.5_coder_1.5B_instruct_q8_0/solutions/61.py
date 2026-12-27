from typing import *
from collections import *

def validate_word_constraint(text: str, N: int, quantifier: str) -> bool:
    text = text.strip()
    word_count = len(text.split())
    
    if quantifier == "at least":
        return word_count >= N
    elif quantifier == "at most":
        return word_count <= N
    elif quantifier == "around":
        tolerance = max(1, int(N * 0.1))
        return word_count >= N - tolerance and word_count <= N + tolerance
    else:
        raise ValueError("Invalid quantifier. Must be one of 'at least', 'at most', or 'around'.")