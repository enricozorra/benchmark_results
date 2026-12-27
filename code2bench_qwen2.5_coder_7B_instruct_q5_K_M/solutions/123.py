import json

def _find_unclosed(json_str: str) -> list:
    stack = []
    string_mode = False
    unclosed_elements = []

    for char in json_str:
        if char == '"':
            string_mode = not string_mode
        elif not string_mode:
            if char == '{' or char == '[':
                stack.append(char)
            elif char == '}' or char == ']':
                if stack and ((char == '}' and stack[-1] == '{') or (char == ']' and stack[-1] == '[')):
                    stack.pop()
                else:
                    unclosed_elements.append(char)

    while stack:
        unclosed_elements.append(stack.pop())

    return list(reversed(unclosed_elements))