from typing import *
from collections import *

def calculate_diff_rate(text1: str, text2: str) -> float:
    if len(text1) == 0 or len(text2) == 0:
        return 1.0
    
    m = len(text1)
    n = len(text2)
    
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        dp[i][0] = i
    
    for j in range(1, n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
    
    return (m + n - dp[m][n]) / max(m, n)