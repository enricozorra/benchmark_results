import re

def _extract_balanced_json(text: str) -> str:
    state = 0
    stack = []
    result = []

    for char in text:
        if char == '{':
            if state == 0 or state == 1:
                stack.append(char)
                state = 2
            else:
                return text
        elif char == '}':
            if state == 2:
                stack.pop()
                state = 1
            else:
                return text
        elif char == '"':
            if state == 0 or state == 1:
                result.append(char)
                state = 3
            elif state == 3:
                result.append(char)
                state = 0
        elif char == '\\':
            if state == 0 or state == 1:
                result.append(char)
                state = 4
            elif state == 4:
                result.append(char)
                state = 0
        else:
            if state == 2:
                stack.pop()
                state = 1
            elif state == 3:
                result.append(char)
            elif state == 4:
                result.append(char)

    if len(stack) > 0:
        return text

    return ''.join(result)