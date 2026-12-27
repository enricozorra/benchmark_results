from typing import Any, Union

def flatten(obj: Union[dict, list, Any], parent_key: str = "", sep: str = ".") -> dict:
    result = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            result.update(flatten(v, new_key, sep=sep))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            new_key = f"{parent_key}{sep}{i}"
            result.update(flatten(v, new_key, sep=sep))
    else:
        result[parent_key] = obj
    return result