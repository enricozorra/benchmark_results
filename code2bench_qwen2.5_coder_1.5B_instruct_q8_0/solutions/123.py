from typing import List

def _find_unclosed(json_str: str) -> List[str]:
    stack = []
    unclosed_elements = []

    for char in json_str:
        if char == '{':
            stack.append(char)
        elif char == '[':
            stack.append(char)
        elif char == '}':
            if not stack or stack.pop() != '{':
                unclosed_elements.append('}')
        elif char == ']':
            if not stack or stack.pop() != '[':
                unclosed_elements.append(']')

    return unclosed_elements