from typing import *
from decimal import Decimal

def format_mins_timer(mins: float) -> str:
    if mins == 0:
        return '0 min'
    
    hours = int(mins // 60)
    minutes = int(mins % 60)
    
    if hours > 0 and minutes == 0:
        return f'{hours} hr'
    elif hours > 0 and minutes != 0:
        return f'{hours} hrs {minutes} min'
    else:
        return f'{minutes} min'