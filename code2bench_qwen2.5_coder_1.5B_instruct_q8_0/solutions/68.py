from typing import Dict, Any

def _set_all_properties_required(schema: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(schema, dict):
        return schema
    
    if "properties" in schema:
        schema["required"] = list(schema["properties"].keys())
    
    for key, value in schema.items():
        if isinstance(value, dict):
            _set_all_properties_required(value)
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    _set_all_properties_required(item)
    
    return schema