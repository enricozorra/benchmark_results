from typing import Dict, List, Union, Any

def rename_keys(data: Union[Dict, List, Any], key_mapping: Dict[str, str]) -> Union[Dict, List, Any]:
    if isinstance(data, dict):
        return {new_key: rename_keys(value, key_mapping) for new_key, value in data.items() if new_key in key_mapping}
    elif isinstance(data, list):
        return [rename_keys(item, key_mapping) for item in data]
    else:
        return data