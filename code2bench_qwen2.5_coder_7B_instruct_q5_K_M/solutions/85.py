from typing import List

def find_boxed_content_with_boxed(text: str) -> List[str]:
    stack = []
    result = []
    current = ""
    depth = 0

    for char in text:
        if char == '\\':
            if len(current) > 0 and current[-1] == 'b' and text[len(current):len(current)+5] == 'boxed{':
                depth += 1
                current += char
            elif depth > 0 and text[len(current):len(current)+2] == '}':
                depth -= 1
                current += char
                if depth == 0:
                    result.append(current)
                    current = ""
            else:
                current += char
        else:
            if depth > 0:
                current += char

    return result