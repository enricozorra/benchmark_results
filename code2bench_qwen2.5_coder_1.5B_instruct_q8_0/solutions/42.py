from typing import *
from collections import *

def count_valid_tags(text: str, tag: str) -> int:
    count = 0
    stack = []
    
    for char in text:
        if char == '<':
            stack.append(char)
        elif char == '>':
            if stack and stack[-1] == '<' and text[stack.index('<') + 1:stack.index('>')].strip() == tag:
                count += 1
                stack.pop()
    
    return count