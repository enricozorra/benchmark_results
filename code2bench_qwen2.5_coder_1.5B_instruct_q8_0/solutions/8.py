from typing import *
from collections import *

def fuzzy_match(prediction: str, reference: str) -> bool:
    if prediction == reference:
        return True
    
    # Check for parentheses match
    if prediction.startswith('(') and prediction.endswith(')') and reference in prediction[1:-1]:
        return True
    
    # Check for number match
    try:
        float(prediction) == float(reference)
        return True
    except ValueError:
        pass
    
    # Check for quote match
    if prediction.replace("'", "").strip() == reference.strip():
        return True
    
    # Check for bracket match
    if prediction.startswith('[') and prediction.endswith(']') and reference in prediction[1:-1]:
        return True
    
    # Check for question mark match
    if prediction.endswith('?') and reference[:-1] == prediction[:-1].replace('?', ''):
        return True
    
    return False