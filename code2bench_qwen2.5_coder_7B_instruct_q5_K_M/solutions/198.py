from typing import List

def _calculate_phrase_similarity(text1: str, text2: str) -> float:
    if not text1 or not text2:
        return 0.0
    
    words1 = text1.lower().split()
    words2 = text2.lower().split()
    
    two_word_phrases1 = set(' '.join(words1[i:i+2]) for i in range(len(words1) - 1))
    three_word_phrases1 = set(' '.join(words1[i:i+3]) for i in range(len(words1) - 2))
    
    two_word_matches = two_word_phrases1.intersection(set(' '.join(words2[i:i+2]) for i in range(len(words2) - 1)))
    three_word_matches = three_word_phrases1.intersection(set(' '.join(words2[i:i+3]) for i in range(len(words2) - 2)))
    
    similarity_score = (len(two_word_matches) * 0.1 + len(three_word_matches) * 0.15)
    return min(similarity_score, 0.3)