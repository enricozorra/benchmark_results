from typing import Any, Dict, List

def _convert_dicts_to_rows(data: List[Dict[str, Any]], headers: List[str]) -> List[List[str]]:
    if not headers:
        raise ValueError("Headers list cannot be empty")
    
    rows = []
    for row in data:
        row_values = [str(value) if value is not None else '' for value in row]
        rows.append(row_values)
    
    return rows