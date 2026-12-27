from typing import *
from collections import *

def format_timer(secs: float) -> str:
    if secs < 1:
        return '0 secs'
    
    days = int(secs // (24 * 3600))
    hours = int((secs % (24 * 3600)) // 3600)
    minutes = int(((secs % (24 * 3600)) % 3600) // 60)
    seconds = ((secs % (24 * 3600)) % 3600) % 60
    
    if days > 0:
        return f'{days} days'
    elif hours > 0:
        return f'{hours} hrs'
    elif minutes > 0:
        return f'{minutes} mins'
    else:
        return f'{seconds} secs'