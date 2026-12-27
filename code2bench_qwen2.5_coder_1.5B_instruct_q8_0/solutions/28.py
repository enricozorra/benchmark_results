from typing import *
from decimal import *

def format_size(bytes_size: int) -> str:
    if bytes_size == 0:
        return '0.0 B'
    
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    unit_index = 0
    
    while bytes_size >= 1024 and unit_index < len(units) - 1:
        bytes_size /= 1024
        unit_index += 1
    
    return f"{round(bytes_size, 1)} {units[unit_index]}"