def similarity_score(s1: str, s2: str) -> float:
    prefix_len = 0
    suffix_len = 0
    
    # Find the common prefix length
    for i in range(min(len(s1), len(s2))):
        if s1[i] == s2[i]:
            prefix_len += 1
        else:
            break
    
    # Find the common suffix length
    for i in range(1, min(len(s1), len(s2)) + 1):
        if s1[-i] == s2[-i]:
            suffix_len += 1
        else:
            break
    
    return len(s1) + len(s2) - 2.0 * (prefix_len + suffix_len)