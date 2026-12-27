from typing import *
from collections import *

def find_matching_parenthesis(expression: str, opening_index: int) -> int:
    stack = []
    for i in range(opening_index + 1, len(expression)):
        if expression[i] == '(':
            stack.append(i)
        elif expression[i] == ')':
            if not stack:
                raise ValueError("No matching closing parenthesis found")
            stack.pop()
    if stack:
        raise ValueError("No matching opening parenthesis found")
    return stack[-1]