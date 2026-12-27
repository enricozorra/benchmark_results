import re

def last_boxed_only_string(string: str) -> str | None:
    pattern = r'\\boxed|\\fbox'
    match = re.search(pattern, string)
    if match:
        start = match.start()
        end = match.end() + 1
        if end < len(string):
            return string[start:end]
        else:
            return string[start:]
    else:
        return None