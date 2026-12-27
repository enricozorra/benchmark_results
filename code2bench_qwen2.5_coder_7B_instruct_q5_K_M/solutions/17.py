from typing import List

def merge_short_sentences_latin(sens: List[str]) -> List[str]:
    if not sens:
        return []
    
    result = []
    i = 0
    while i < len(sens):
        current_sentence = sens[i]
        words = current_sentence.split()
        
        if len(words) <= 2:
            if i + 1 < len(sens):
                next_sentence = sens[i + 1]
                merged_sentence = current_sentence + " " + next_sentence
                result.append(merged_sentence)
                i += 2
            else:
                result.append(current_sentence)
                i += 1
        else:
            result.append(current_sentence)
            i += 1
    
    return result