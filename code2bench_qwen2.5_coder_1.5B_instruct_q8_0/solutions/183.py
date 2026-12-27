from typing import *
from collections import *

def isqrt(n: int) -> int:
    if n < 0:
        raise ValueError("The square root of a negative number is not defined in the set of integers.")
    
    x = n // 2 + 1
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y