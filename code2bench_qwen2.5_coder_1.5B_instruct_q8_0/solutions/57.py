from typing import Dict, Any

def parse_hp_string(hp_string: str) -> Dict[str, Any]:
    hp_dict = {}
    for pair in hp_string.split(','):
        key, value = pair.split('=')
        if '.' in key:
            keys = key.split('.')
            current_dict = hp_dict
            for k in keys[:-1]:
                if k not in current_dict:
                    current_dict[k] = {}
                current_dict = current_dict[k]
            current_dict[keys[-1]] = convert_value(value)
        else:
            hp_dict[key] = convert_value(value)
    return hp_dict

def convert_value(value: str) -> Any:
    try:
        if value.lower() == 'true':
            return True
        elif value.lower() == 'false':
            return False
        elif '.' in value:
            return float(value)
        else:
            return int(value)
    except ValueError:
        return value