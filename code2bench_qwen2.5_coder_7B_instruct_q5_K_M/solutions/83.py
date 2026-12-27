from typing import List

def is_properly_closed(text: str) -> bool:
    quote_count = 0
    stack: List[str] = []

    for char in text:
        if char == "'":
            if len(stack) > 0 and stack[-1] == "\\":
                stack.pop()
            else:
                quote_count += 1
        elif char == "[":
            stack.append(char)
        elif char == "]":
            if not stack or stack[-1] != "[":
                return False
            stack.pop()

    return quote_count % 2 == 0 and len(stack) == 0