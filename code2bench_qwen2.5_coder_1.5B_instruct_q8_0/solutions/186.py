from typing import List, Dict, Any

def format_tool_descriptions(schemas: List[Dict[str, Any]]) -> str:
    formatted_description = ""
    for schema in schemas:
        name = schema['name']
        description = schema['description']
        args = schema['args']
        examples = schema.get('examples', [])
        returns = schema.get('returns', '')

        formatted_description += f"{name}: {description}\n"
        if args:
            formatted_description += "Arguments:\n"
            for arg_name, arg_info in args.items():
                description = arg_info.get('description')
                default = arg_info.get('default')
                formatted_description += f"  - {arg_name}: {description} (Default: {default})\n"
        if examples:
            formatted_description += "Examples:\n"
            for example in examples:
                formatted_description += f"  - {example}\n"
        if returns:
            formatted_description += f"Returns: {returns}\n\n"

    return formatted_description