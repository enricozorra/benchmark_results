from typing import List, Union

def get_predicates(conds: Union[str, List]) -> List[str]:
    if isinstance(conds, str):
        return []
    
    predicates = []
    for item in conds:
        if isinstance(item, list):
            predicates.extend(get_predicates(item))
        else:
            predicates.append(item)
    
    return predicates