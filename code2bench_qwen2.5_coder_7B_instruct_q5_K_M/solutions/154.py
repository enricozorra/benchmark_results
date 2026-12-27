import re

def split_parameters(params_str: str) -> list:
    stack = []
    result = []
    current_param = ''
    for char in params_str:
        if char in '<[({':
            stack.append(char)
        elif char in ')>}]':
            stack.pop()
        current_param += char
        if not stack and current_param.strip():
            result.append(current_param.strip())
            current_param = ''
    return result