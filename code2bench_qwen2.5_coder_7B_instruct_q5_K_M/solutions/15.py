from typing import Optional

def _truncate(value: str, max_chars: Optional[int], ellipsis: str) -> str:
    if max_chars is None or max_chars <= 0:
        return ""
    if len(value) <= max_chars:
        return value
    if len(ellipsis) > max_chars:
        return value[:max_chars]
    truncated = value[:max_chars - len(ellipsis)]
    return truncated + ellipsis