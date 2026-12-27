from typing import List, Dict

def group_sentences(corrected_srt: List[Dict[str, float]], threshold: float = 1.0) -> List[List[Dict[str, float]]]:
    grouped_sentences = []
    current_group = [corrected_srt[0]]

    for sentence in corrected_srt[1:]:
        if sentence['start'] - current_group[-1]['end'] <= threshold:
            current_group.append(sentence)
        else:
            grouped_sentences.append(current_group)
            current_group = [sentence]

    grouped_sentences.append(current_group)  # Add the last group

    return grouped_sentences