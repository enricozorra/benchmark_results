from typing import List

def _split_respecting_brackets(content: str) -> List[str]:
    parts = []
    current_part = ""
    bracket_depth = 0

    for char in content:
        if char == ',' and bracket_depth == 0:
            parts.append(current_part.strip())
            current_part = ""
        elif char == '[':
            bracket_depth += 1
        elif char == ']':
            bracket_depth -= 1
        current_part += char

    # Add the last part if it's not empty
    if current_part:
        parts.append(current_part.strip())

    return parts[:3]