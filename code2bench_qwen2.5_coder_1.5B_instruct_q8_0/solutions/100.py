from typing import List, Union, Dict

def extract_weave_refs_from_value(value: Union[str, Dict, List]) -> List[str]:
    if isinstance(value, str):
        return [value] if value.startswith('weave:///') else []
    elif isinstance(value, dict):
        return sum([extract_weave_refs_from_value(v) for v in value.values()], [])
    elif isinstance(value, list):
        return sum([extract_weave_refs_from_value(item) for item in value], [])
    else:
        return []