from typing import List

def build_buckets(mantissa_lst: List[int], max_value: int) -> List[int]:
    buckets = []
    power_of_10 = 1
    
    for mantissa in mantissa_lst:
        value = mantissa * power_of_10
        if value > max_value:
            break
        buckets.append(value)
        power_of_10 *= 10
    
    return sorted(buckets)