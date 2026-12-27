from typing import List, Dict, Any

def list_of_dict_to_dict_of_list(list_of_dict: List[Dict[Any, Any]]) -> Dict[Any, List[Any]]:
    if not list_of_dict:
        return {}
    
    first_dict = list_of_dict[0]
    keys = set(first_dict.keys())
    
    for d in list_of_dict:
        assert all(key in d for key in keys), "All dictionaries must have the same keys."
    
    result = {key: [d[key] for d in list_of_dict] for key in keys}
    return result