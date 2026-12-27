from typing import List

def find_boxed_content_with_boxed(text: str) -> List[str]:
    result = []
    current_level = 0
    start_index = 0

    for i, char in enumerate(text):
        if char == '\\':
            continue
        elif char == '{':
            current_level += 1
        elif char == '}':
            current_level -= 1
            if current_level == 0:
                result.append(text[start_index:i + 1])
                start_index = i + 1

    return result