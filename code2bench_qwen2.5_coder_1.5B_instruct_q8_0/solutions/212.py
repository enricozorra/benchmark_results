from typing import Any, List

def prepare_value(value: Any) -> List[Any]:
    if value is None or isinstance(value, str) and not value.strip():
        return []
    elif isinstance(value, list):
        return value
    elif isinstance(value, str):
        return [item.lower().strip() for item in value.split(',')]
    else:
        return value