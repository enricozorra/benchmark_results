import re

def _fix_fracs(string: str) -> str:
    return re.sub(r'\\frac', r'\\frac{}{}", string)