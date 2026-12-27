from typing import List

def _calculate_phrase_similarity(text1: str, text2: str) -> float:
    if not text1 or not text2:
        return 0.0
    
    phrases1 = set()
    phrases2 = set()
    
    # Extract two-word phrases from text1
    for i in range(len(text1) - 1):
        phrases1.add(text1[i:i+2].lower())
    
    # Extract three-word phrases from text1
    for i in range(len(text1) - 2):
        phrases1.add(text1[i:i+3].lower())
    
    # Extract two-word phrases from text2
    for i in range(len(text2) - 1):
        phrases2.add(text2[i:i+2].lower())
    
    # Extract three-word phrases from text2
    for i in range(len(text2) - 2):
        phrases2.add(text2[i:i+3].lower())
    
    # Calculate similarity score
    matching_phrases = phrases1.intersection(phrases2)
    total_score = sum(0.1 if phrase in matching_phrases else 0.0 for phrase in phrases1)
    total_score += sum(0.15 if phrase in matching_phrases else 0.0 for phrase in phrases2)
    
    # Cap the similarity score at 0.3
    return min(total_score, 0.3)