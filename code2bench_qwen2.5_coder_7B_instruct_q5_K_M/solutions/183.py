import math

def isqrt(n: int) -> int:
    if n < 0:
        raise ValueError("Cannot compute the integer square root of a negative number.")
    
    if n == 0 or n == 1:
        return n
    
    x = n // 2
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y