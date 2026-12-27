from typing import Dict, Any

def deep_merge(defaults: Dict[str, Any], current: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(current, dict) or not isinstance(defaults, dict):
        return defaults
    
    merged = current.copy()
    for key, value in defaults.items():
        if key in merged:
            if isinstance(value, dict) and isinstance(merged[key], dict):
                merged[key] = deep_merge(value, merged[key])
            elif type(value) != type(merged[key]):
                merged[key] = value
        else:
            merged[key] = value
    
    return merged