from typing import List, Dict

def group_sentences(corrected_srt: List[Dict[str, float]], threshold: float = 1.0) -> List[List[Dict[str, float]]:
    if not corrected_srt:
        return []

    grouped_sentences = [[corrected_srt[0]]]
    for sentence in corrected_srt[1:]:
        last_end_time = grouped_sentences[-1][-1]['end']
        if sentence['start'] - last_end_time <= threshold:
            grouped_sentences[-1].append(sentence)
        else:
            grouped_sentences.append([sentence])

    return grouped_sentences