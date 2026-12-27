from typing import *
from collections import *

def seconds_to_time_string(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("Seconds must be a non-negative integer")
    
    time_units = {
        'hours': 3600,
        'minutes': 60,
        'seconds': 1
    }
    
    time_str = []
    for unit, value in time_units.items():
        if seconds >= value:
            count = seconds // value
            time_str.append(f"{count} {unit}")
            seconds %= value
    
    return ', '.join(time_str)