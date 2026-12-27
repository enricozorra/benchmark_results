import numpy as np

def levenshtein_distance(s1: str, s2: str) -> int:
    if len(s1) < len(s2):
        s1, s2 = s2, s1
    
    if not s1:
        return len(s2)
    
    distances = np.zeros((len(s1) + 1, len(s2) + 1), dtype=int)
    
    for i in range(len(s1) + 1):
        distances[i][0] = i
    for j in range(len(s2) + 1):
        distances[0][j] = j
    
    for i in range(1, len(s1) + 1):
        for j in range(1, len(s2) + 1):
            if s1[i - 1] == s2[j - 1]:
                cost = 0
            else:
                cost = 1
            
            distances[i][j] = min(distances[i - 1][j] + 1,
                                  distances[i][j - 1] + 1,
                                  distances[i - 1][j - 1] + cost)
    
    return distances[len(s1)][len(s2)]