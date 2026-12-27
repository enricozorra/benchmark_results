from typing import Dict, Any

def deep_merge(defaults: Dict[str, Any], current: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(defaults, dict) or not isinstance(current, dict):
        return defaults
    
    merged = {}
    
    for key in defaults:
        if key in current:
            if isinstance(defaults[key], dict) and isinstance(current[key], dict):
                merged[key] = deep_merge(defaults[key], current[key])
            elif type(defaults[key]) == type(current[key]):
                merged[key] = defaults[key]
            else:
                merged[key] = defaults[key]
        else:
            merged[key] = defaults[key]
    
    for key in current:
        if key not in merged:
            merged[key] = current[key]
    
    return merged