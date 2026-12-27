import re

def last_boxed_only_string(string: str) -> str | None:
    pattern = r'\\boxed\s*\{[^}]*\}|\\fbox\s*\{[^}]*\}'
    matches = re.findall(pattern, string)
    return matches[-1] if matches else None