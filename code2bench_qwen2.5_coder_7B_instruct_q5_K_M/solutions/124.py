from typing import Dict, Any, Union

def flatten_state_dict(obj: Union[dict, list, Any], parent_key: str = "", sep: str = ".") -> Dict[str, Any]:
    result = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            result.update(flatten_state_dict(v, new_key, sep))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            new_key = f"{parent_key}{sep}{i}"
            result.update(flatten_state_dict(v, new_key, sep))
    else:
        result[parent_key] = obj
    return result