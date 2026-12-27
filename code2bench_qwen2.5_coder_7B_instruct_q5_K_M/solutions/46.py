import re

def _fix_sqrt(string: str) -> str:
    pattern = r'\\sqrt\(([^)]+)\)'
    def replacer(match):
        arg = match.group(1)
        if not (arg.startswith('{') and arg.endswith('}')):
            return f'\\sqrt{{{arg}}}'
        return match.group(0)
    return re.sub(pattern, replacer, string)