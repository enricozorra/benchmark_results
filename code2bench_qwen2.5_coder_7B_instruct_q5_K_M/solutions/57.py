from typing import Dict, Any

def parse_hp_string(hp_string: str) -> Dict[str, Any]:
    result = {}
    pairs = hp_string.split(',')
    for pair in pairs:
        key, value = pair.split('=')
        keys = key.split('.')
        current_dict = result
        for k in keys[:-1]:
            if k not in current_dict:
                current_dict[k] = {}
            current_dict = current_dict[k]
        last_key = keys[-1]
        try:
            if value.lower() == 'true':
                current_dict[last_key] = True
            elif value.lower() == 'false':
                current_dict[last_key] = False
            else:
                current_dict[last_key] = int(value) if value.isdigit() else float(value)
        except ValueError:
            current_dict[last_key] = value
    return result