from typing import Dict, Any

def trim_schema(schema: Dict[str, Any]) -> Dict[str, Any]:
    if 'title' in schema:
        del schema['title']
    
    if 'default' in schema and schema['default'] is None:
        del schema['default']
    
    if 'anyOf' in schema:
        types = [t for t in schema['anyOf'] if t != 'null']
        if types:
            schema['type'] = types
        del schema['anyOf']
    
    if 'properties' in schema:
        schema['properties'] = {key: trim_schema(value) for key, value in schema['properties'].items()}
    
    return schema