from typing import Dict, Any

def trim_schema(schema: Dict[str, Any]) -> Dict[str, Any]:
    if 'title' in schema:
        del schema['title']
    
    if 'default' in schema and schema['default'] is None:
        del schema['default']
    
    if 'anyOf' in schema:
        types = [type_ for type_ in schema['anyOf'] if type_ != 'null']
        schema['type'] = types
    
    for key, value in schema.items():
        if isinstance(value, dict):
            trim_schema(value)