from typing import *
from collections import *

def similarity_score(s1: str, s2: str) -> float:
    if s1 == s2:
        return 0.0
    
    prefix_len = min(len(s1), len(s2))
    suffix_len = min(prefix_len, max(0, len(s1) - len(s2)))
    
    common_prefix = s1[:prefix_len]
    common_suffix = s2[-suffix_len:]
    
    if common_prefix == common_suffix:
        return 0.0
    
    score = len(s1) + len(s2) - 2.0 * (prefix_len + suffix_len)
    return score