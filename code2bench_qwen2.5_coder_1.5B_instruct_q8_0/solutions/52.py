from typing import List

def sample_indices(N: int, stride: int, expand_ratio: float, c: int) -> List[int]:
    indices = []
    current_width = stride
    for i in range(0, N, current_width):
        start_index = max(0, i - c)
        end_index = min(N, i + c + 1)
        indices.extend(range(start_index, end_index))
        current_width *= expand_ratio
    return indices