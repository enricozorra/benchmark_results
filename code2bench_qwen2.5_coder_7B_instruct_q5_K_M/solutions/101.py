import math

def _round_up_to_multiple_of_128_within_limit(x: int, limit: int) -> int:
    assert limit >= 128 and limit % 128 == 0, "Limit must be at least 128 and a multiple of 128"
    
    if x <= 128:
        return 128
    elif x < limit:
        return math.ceil(x / 128) * 128
    else:
        for i in range(limit, 511, -128):
            if x % i == 0:
                return i
        return limit