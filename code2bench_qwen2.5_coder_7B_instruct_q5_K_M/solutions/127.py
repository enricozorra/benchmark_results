from typing import List, Union

def get_predicates(conds: Union[str, List]) -> List[str]:
    if isinstance(conds, str):
        return []
    elif not isinstance(conds, list):
        raise AssertionError("Input must be a list or a string.")
    
    predicates = []
    for item in conds:
        if isinstance(item, list) and len(item) > 0:
            predicates.append(item[0])
        elif isinstance(item, str):
            predicates.append(item)
    
    return predicates