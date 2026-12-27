from typing import List

def merge_short_sentences_latin(sens: List[str]) -> List[str]:
    if not sens:
        return sens
    
    merged_sens = []
    for i in range(len(sens)):
        if len(sens[i].split()) <= 2:
            if i == 0 or len(merged_sens[-1].split()) > 2:
                merged_sens.append(sens[i])
            else:
                merged_sens[-1] += " " + sens[i]
        else:
            merged_sens.append(sens[i])
    
    return merged_sens