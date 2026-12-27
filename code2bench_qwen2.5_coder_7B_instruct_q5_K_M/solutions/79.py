def find_matching_parenthesis(expression: str, opening_index: int) -> int:
    stack = []
    for i in range(opening_index, len(expression)):
        if expression[i] == '(':
            stack.append(i)
        elif expression[i] == ')':
            if not stack:
                raise ValueError("No matching closing parenthesis found.")
            stack.pop()
            if not stack:
                return i
    raise ValueError("No matching closing parenthesis found.")