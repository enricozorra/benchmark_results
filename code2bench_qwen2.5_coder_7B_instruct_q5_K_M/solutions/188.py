from typing import List

def compress_token_type_ids(token_type_ids: List[int]) -> int:
    for i, value in enumerate(token_type_ids):
        if value == 1:
            return i
        elif value > 1:
            raise ValueError("Token type IDs should only contain 0s and 1s.")
    return len(token_type_ids)