from typing import List

def get_parenthetical_substrings(text: str) -> List[str]:
    stack = []
    result = []
    for i, char in enumerate(text):
        if char == '(':
            stack.append(i)
        elif char == ')':
            start = stack.pop()
            substring = text[start:i+1]
            if not stack:
                result.append(substring)
            else:
                result[-1] += substring
    return result