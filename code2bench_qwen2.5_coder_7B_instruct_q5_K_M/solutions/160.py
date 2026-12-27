import json

def _extract_balanced_json(text: str) -> str:
    stack = []
    in_string = False
    escape_next = False
    start_index = -1
    end_index = -1

    for i, char in enumerate(text):
        if escape_next:
            escape_next = False
            continue

        if char == '"':
            in_string = not in_string

        if in_string:
            continue

        if char == '\\':
            escape_next = True
            continue

        if char == '{' and not stack:
            start_index = i
            stack.append(char)
        elif char == '{':
            stack.append(char)
        elif char == '}':
            if stack:
                stack.pop()
                if not stack:
                    end_index = i
                    break

    if start_index != -1 and end_index != -1:
        json_str = text[start_index:end_index + 1]
        try:
            json.loads(json_str)
            return json_str
        except json.JSONDecodeError:
            pass

    return text