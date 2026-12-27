from typing import List

def merge_short_sentences_en(sens: List[str]) -> List[str]:
    if not sens or len(sens) == 1:
        return sens
    
    merged_sens = []
    for i in range(len(sens)):
        if len(sens[i].split()) <= 2:
            if i < len(sens) - 1:
                merged_sens.append(sens[i] + " " + sens[i+1])
            else:
                merged_sens.append(sens[i])
        else:
            merged_sens.append(sens[i])
    
    return merged_sens