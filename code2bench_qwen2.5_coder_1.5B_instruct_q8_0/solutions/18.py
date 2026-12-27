from typing import List

def merge_short_sentences_zh(sens: List[str]) -> List[str]:
    if not sens or len(sens) == 1:
        return sens
    
    for i in range(len(sens) - 2, -1, -1):
        if len(sens[i]) <= 2:
            sens[i] += sens[i + 1]
            del sens[i + 1]
    
    return sens