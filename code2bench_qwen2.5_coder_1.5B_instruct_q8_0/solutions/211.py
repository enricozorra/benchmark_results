from typing import List

def _get_device_combinations(device_indices: List[int]) -> List[List[int]]:
    device_indices.sort()
    combinations = []
    for i in range(1, len(device_indices) + 1):
        for combination in itertools.combinations(device_indices, i):
            combinations.append(sorted(list(combination)))
    return sorted(combinations)