def format_dict_to_string(data: dict, indent_level: int = 0, use_colon: bool = True) -> str:
    if not isinstance(data, dict):
        return str(data)
    
    result = []
    for key, value in data.items():
        if isinstance(value, dict):
            nested_result = format_dict_to_string(value, indent_level + 2, use_colon)
            result.append(f"{' ' * indent_level}{key}: {nested_result}")
        else:
            if use_colon:
                result.append(f"{' ' * indent_level}{key}: {value}")
            else:
                result.append(f"{' ' * indent_level}{key} {value}")
    
    return '\n'.join(result)