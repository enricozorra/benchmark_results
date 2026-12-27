from typing import Any, Dict, List

def _convert_dicts_to_rows(data: List[Dict[str, Any]], headers: List[str]) -> List[List[str]]:
    if not headers:
        raise ValueError("Headers list cannot be empty")
    
    return [[str(row.get(header, '')) for header in headers] for row in data]