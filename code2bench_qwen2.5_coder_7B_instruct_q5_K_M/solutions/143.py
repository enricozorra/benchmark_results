from typing import List

def merge_short_sentences_en(sens: List[str]) -> List[str]:
    if not sens:
        return []

    result = []
    i = 0
    while i < len(sens):
        if len(sens[i].split()) <= 2 and i + 1 < len(sens):
            merged_sentence = sens[i] + ' ' + sens[i + 1]
            result.append(merged_sentence)
            i += 2
        else:
            result.append(sens[i])
            i += 1

    return result