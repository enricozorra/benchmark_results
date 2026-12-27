from typing import Union

def count_todos(obj: Union[dict, list, str]) -> int:
    count = 0
    if isinstance(obj, dict):
        for value in obj.values():
            count += count_todos(value)
    elif isinstance(obj, list):
        for item in obj:
            count += count_todos(item)
    elif isinstance(obj, str) and obj.strip().startswith('TODO: translate'):
        count = 1
    return count