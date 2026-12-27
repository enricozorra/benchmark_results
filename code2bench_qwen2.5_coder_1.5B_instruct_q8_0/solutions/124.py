from typing import Dict, Any, Union

def flatten_state_dict(obj: Union[dict, list, Any], parent_key: str = "", sep: str = ".") -> Dict[str, Any]:
    if isinstance(obj, dict):
        for key, value in obj.items():
            flatten_state_dict(value, f"{parent_key}{sep}{key}", sep)
    elif isinstance(obj, list):
        for index, item in enumerate(obj):
            flatten_state_dict(item, f"{parent_key}{sep}{index}", sep)
    else:
        return {parent_key: obj}