from typing import Optional

def extract_boxed_answer(text: str) -> Optional[str]:
    stack = []
    result = ""
    in_boxed = False
    for char in text:
        if char == '{':
            if in_boxed:
                stack.append(char)
            else:
                in_boxed = True
        elif char == '}':
            if in_boxed:
                if stack:
                    stack.pop()
                else:
                    in_boxed = False
                    result += char
        elif in_boxed:
            if not stack:
                result += char
    return result.strip('%').strip()