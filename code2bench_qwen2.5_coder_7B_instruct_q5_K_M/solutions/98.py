from typing import Any

def format_dict_to_string(data: dict, indent_level: int = 0, use_colon: bool = True) -> str:
    if not isinstance(data, dict):
        return str(data)
    
    formatted_str = ""
    for key, value in data.items():
        separator = ": " if use_colon else " "
        if isinstance(value, dict):
            formatted_str += f"{key}{separator}\n{'  ' * (indent_level + 1)}{format_dict_to_string(value, indent_level + 1, use_colon)}"
        else:
            formatted_str += f"{key}{separator}{value}\n"
    
    return formatted_str.strip()