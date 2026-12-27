from typing import *
from decimal import *

def human_count(n: int) -> str:
    if n < 1000:
        return str(n)
    
    scale_labels = ['K', 'M', 'B', 'T']
    scale_index = 0
    
    while n >= 1000 and scale_index < len(scale_labels):
        n /= 1000
        scale_index += 1
    
    rounded_n = round(n, 2)
    
    return f"{rounded_n}{scale_labels[scale_index]}"