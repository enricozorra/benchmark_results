from typing import List

def _split_respecting_brackets(content: str) -> List[str]:
    stack = []
    result = []
    current_part = ""
    in_bracket = False
    
    for char in content:
        if char == '[':
            in_bracket = True
            stack.append(char)
            current_part += char
        elif char == ']':
            in_bracket = False
            stack.pop()
            current_part += char
        elif char == ',' and not in_bracket:
            if len(stack) == 0:
                result.append(current_part.strip())
                current_part = ""
        else:
            current_part += char
    
    result.append(current_part.strip())
    
    while len(result) > 3:
        last_part = result.pop()
        second_last_part = result[-1]
        result[-1] = f"{second_last_part},{last_part}"
    
    return result