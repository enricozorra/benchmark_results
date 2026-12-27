from typing import Dict, Any

def _set_all_properties_required(schema: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(schema, dict):
        return schema
    
    if "properties" in schema:
        schema["required"] = list(schema["properties"].keys())
    
    for key, value in schema.items():
        if isinstance(value, dict):
            schema[key] = _set_all_properties_required(value)
        elif isinstance(value, list):
            schema[key] = [_set_all_properties_required(item) for item in value]
    
    return schema