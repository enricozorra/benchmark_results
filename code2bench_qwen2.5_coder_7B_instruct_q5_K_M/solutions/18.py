from typing import List

def merge_short_sentences_zh(sens: List[str]) -> List[str]:
    i = 0
    while i < len(sens) - 1:
        if len(sens[i]) <= 2:
            sens[i] += sens[i + 1]
            del sens[i + 1]
        else:
            i += 1
    return sens