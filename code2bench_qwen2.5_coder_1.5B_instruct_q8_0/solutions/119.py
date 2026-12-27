from typing import *
from math import *

def _human_bytes(n: float) -> str:
    units = ['B', 'KB', 'MB', 'GB', 'TB', 'PB']
    if n == 0:
        return '0B'
    
    unit_index = int(log10(n) / log10(1024))
    unit = units[unit_index]
    value = round(n / (1024 ** unit_index), 2)
    
    return f"{value}{unit}"