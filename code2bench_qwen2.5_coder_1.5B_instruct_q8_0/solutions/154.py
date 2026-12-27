from typing import List

def split_parameters(params_str: str) -> List[str]:
    result = []
    current_param = ""
    depth = 0

    for char in params_str:
        if char == ',' and depth == 0:
            result.append(current_param)
            current_param = ""
        elif char == '<':
            depth += 1
        elif char == '>':
            depth -= 1
        else:
            current_param += char

    # Add the last parameter if it's not empty
    if current_param:
        result.append(current_param)

    return result