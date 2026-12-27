import re

def fix_sqrt(string: str) -> str:
    return re.sub(r'\\sqrt(\w+)', r'\\sqrt{\1}', string)