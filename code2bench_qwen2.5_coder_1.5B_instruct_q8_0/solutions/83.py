from collections import deque

def is_properly_closed(text: str) -> bool:
    stack = deque()
    quote_count = 0
    
    for char in text:
        if char == "'":
            if char == '\\':
                continue
            quote_count += 1
        elif char == '[':
            stack.append(char)
        elif char == ']':
            if not stack or stack.pop() != '[':
                return False
    
    return quote_count % 2 == 0 and not stack