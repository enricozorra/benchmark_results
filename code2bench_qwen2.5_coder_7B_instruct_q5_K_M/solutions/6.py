from typing import List

def extract_boxed(text: str) -> List[str]:
    result = []
    stack = []
    current = ""
    
    for char in text:
        if char == '\\':
            if len(stack) > 0 and stack[-1] == 'boxed':
                current += char
            else:
                continue
        elif char == '{':
            if len(stack) > 0 and stack[-1] == 'boxed':
                stack.append('{')
                current += char
            else:
                continue
        elif char == '}':
            if len(stack) > 0 and stack[-1] == '{':
                stack.pop()
                current += char
                if not stack or stack[-1] != 'boxed':
                    result.append(current[6:-1])  # Remove \boxed{...}
                    current = ""
            else:
                continue
        elif len(stack) > 0 and stack[-1] == 'boxed':
            current += char
    
    return result