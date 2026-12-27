from typing import Union

def _fix_a_slash_b(string: str) -> str:
    if '/' in string and len(string.split('/')) == 2:
        a, b = string.split('/')
        if 'sqrt' not in a and 'sqrt' not in b:
            try:
                return f'\\frac{{{a}}}{{{b}}}'
            except ValueError:
                pass
    return string