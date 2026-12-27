from typing import Optional

def _truncate(value: str, max_chars: Optional[int], ellipsis: str) -> str:
    if max_chars is None or max_chars <= 0:
        return value
    
    if len(value) > max_chars:
        if ellipsis:
            return value[:max_chars - len(ellipsis)] + ellipsis
        else:
            return value[:max_chars]
    
    return value