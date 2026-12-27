from typing import List
from itertools import combinations

def _get_device_combinations(device_indices: List[int]) -> List[List[int]]:
    device_indices.sort()
    result = []
    for r in range(1, len(device_indices) + 1):
        result.extend(sorted(combinations(device_indices, r)))
    return result