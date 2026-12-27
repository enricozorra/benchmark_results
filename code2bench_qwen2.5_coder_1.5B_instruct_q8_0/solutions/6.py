from typing import List

def extract_boxed(text: str) -> List[str]:
    result = []
    depth = 0
    current_content = ""

    for char in text:
        if char == '\\':
            continue
        elif char == '{':
            depth += 1
            current_content += char
        elif char == '}':
            depth -= 1
            current_content += char
            if depth == 0:
                result.append(current_content)
                current_content = ""
    return result