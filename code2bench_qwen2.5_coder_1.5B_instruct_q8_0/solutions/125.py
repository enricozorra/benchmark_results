from typing import Any, Union

def flatten(obj: Union[dict, list, Any], parent_key: str = "", sep: str = ".") -> dict:
    if isinstance(obj, dict):
        for key, value in obj.items():
            flatten(value, f"{parent_key}{sep}{key}", sep)
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            flatten(value, f"{parent_key}{sep}{index}", sep)
    else:
        return {parent_key: obj}