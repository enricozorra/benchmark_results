from typing import List, Tuple, Dict, Any

def conditioning_set_values(conditioning: List[Tuple[str, Dict[str, Any]]], values: Dict[str, Any] = {}, append: bool = False) -> List[Tuple[str, Dict[str, Any]]]:
    updated_conditioning = []
    for key, dictionary in conditioning:
        if key in dictionary:
            if append:
                dictionary[key].extend(values.get(key, []))
            else:
                dictionary[key] = values.get(key, [])
        else:
            dictionary.update(values)
        updated_conditioning.append((key, dictionary))
    return updated_conditioning