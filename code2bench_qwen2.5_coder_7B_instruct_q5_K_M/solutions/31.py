import re

def extract_boxed_content(ans: str) -> str:
    pattern = r'\\boxed\{([^{}]*)\}'
    matches = list(re.finditer(pattern, ans))
    if not matches:
        return ans
    last_match = matches[-1]
    content = last_match.group(1)
    stack = []
    for char in content:
        if char == '{':
            stack.append(char)
        elif char == '}':
            if not stack:
                return ans
            stack.pop()
    if stack:
        return ans
    return content