from typing import *
from fractions import Fraction

def _fix_a_slash_b(string: str) -> str:
    if '/' not in string:
        return string
    
    parts = string.split('/')
    
    for i, part in enumerate(parts):
        if 'sqrt' in part:
            continue
        
        try:
            parts[i] = str(Fraction(part))
        except ValueError:
            pass
    
    return '/'.join(parts)