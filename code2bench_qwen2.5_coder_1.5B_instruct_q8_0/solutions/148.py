from typing import *
from collections import *

def time_to_24hrtime(hhmmss: str) -> str:
    if not ':' in hhmmss:
        return hhmmss
    
    parts = hhmmss.split(':')
    
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        return hhmmss
    
    hour, minute, second = map(int, parts)
    
    if 'a' in hhmmss.lower():
        if hour == 12:
            hour = 0
        elif hour < 12:
            hour += 12
    elif 'p' in hhmmss.lower():
        if hour != 12:
            hour += 12
    
    return f"{hour:02d}:{minute:02d}:{second:02d}"