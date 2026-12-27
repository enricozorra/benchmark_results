from typing import Union

def count_todos(obj: Union[dict, list, str]) -> int:
    if isinstance(obj, dict):
        return sum(count_todos(value) for value in obj.values())
    elif isinstance(obj, list):
        return sum(count_todos(item) for item in obj)
    elif isinstance(obj, str):
        return obj.strip().startswith('TODO: translate')
    else:
        return 0