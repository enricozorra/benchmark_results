from typing import *
from collections import *

def _round_up_to_multiple_of_128_within_limit(x: int, limit: int) -> int:
    assert limit >= 128 and limit % 128 == 0, "limit must be at least 128 and a multiple of 128"
    
    if x <= 128:
        return 128
    
    if x < limit:
        return (x + 127) // 128 * 128
    
    for i in range(limit, 513, -128):
        if x % i == 0:
            return i