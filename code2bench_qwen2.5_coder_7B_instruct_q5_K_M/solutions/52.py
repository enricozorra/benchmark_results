from typing import List

def sample_indices(N: int, stride: int, expand_ratio: float, c: int) -> List[int]:
    indices = []
    current_stride = stride
    i = 0
    
    while i < N:
        bucket_end = min(i + current_stride, N)
        for j in range(bucket_end):
            if (j - i) % (current_stride // (c + 1)) == 0:
                indices.append(j)
        i += current_stride
        current_stride *= expand_ratio
    
    return indices