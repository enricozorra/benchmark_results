import re

def fix_fracs(string: str) -> str:
    return re.sub(r'\\frac(\w+)(\w+)', r'\\frac{\1}{\2}', string)