from typing import List, Dict, Any

def list_of_dict_to_dict_of_list(list_of_dict: List[Dict[Any, Any]]) -> Dict[Any, List[Any]]:
    if not list_of_dict:
        return {}
    
    keys = set(list_of_dict[0].keys())
    result = {key: [] for key in keys}
    
    for dictionary in list_of_dict:
        assert set(dictionary.keys()) == keys, "All dictionaries must have the same keys."
        for key, value in dictionary.items():
            result[key].append(value)
    
    return result