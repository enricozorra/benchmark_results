from typing import List

def compress_token_type_ids(token_type_ids: List[int]) -> int:
    for i, token in enumerate(token_type_ids):
        if token == 1:
            return i
    return len(token_type_ids)