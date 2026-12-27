from typing import Dict

def diff_dicts(dict1: Dict, dict2: Dict) -> Dict:
    result = {}
    for key in dict1:
        if key not in dict2 or dict1[key] != dict2[key]:
            result[key] = dict1[key]
    return result