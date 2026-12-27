from typing import List, Tuple, Dict, Any

def conditioning_set_values(conditioning: List[Tuple[str, Dict[str, Any]]], values: Dict[str, Any] = {}, append: bool = False) -> List[Tuple[str, Dict[str, Any]]:
    updated_conditioning = []
    for key, dict_ in conditioning:
        new_dict = dict_.copy()
        for k, v in values.items():
            if k in new_dict and append:
                if isinstance(new_dict[k], list):
                    new_dict[k].append(v)
                else:
                    new_dict[k] = [new_dict[k], v]
            else:
                new_dict[k] = v
        updated_conditioning.append((key, new_dict))
    return updated_conditioning