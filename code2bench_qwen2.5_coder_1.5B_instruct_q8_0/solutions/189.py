from typing import List

def build_buckets(mantissa_lst: List[int], max_value: int) -> List[int]:
    buckets = []
    current_value = 10 ** 0
    for mantissa in mantissa_lst:
        while current_value <= max_value:
            buckets.append(current_value)
            current_value *= 10
    return sorted(buckets)