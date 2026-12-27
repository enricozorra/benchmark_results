from typing import List, Dict, Any

def format_tool_descriptions(schemas: List[Dict[str, Any]]) -> str:
    formatted_description = ""
    for schema in schemas:
        formatted_description += f"**{schema['name']}**: {schema['description']}\n"
        if 'args' in schema:
            formatted_description += "Arguments:\n"
            for arg_name, arg_details in schema['args'].items():
                default_value = arg_details.get('default', 'None')
                formatted_description += f"  - `{arg_name}`: {arg_details['description']} (Default: {default_value})\n"
        if 'examples' in schema:
            formatted_description += "Examples:\n"
            for example in schema['examples']:
                formatted_description += f"  - {example}\n"
        if 'returns' in schema:
            formatted_description += f"Returns: {schema['returns']}\n\n"
    return formatted_description