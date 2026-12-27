from typing import List

def find_closest_aspect_ratio(aspect_ratio: float, target_ratios: List[List[int]], width: int, height: int, image_size: int) -> List[int]:
    closest_ratio = None
    min_diff = float('inf')
    
    for ratio in target_ratios:
        diff = abs(ratio[0] / ratio[1] - aspect_ratio)
        if diff < min_diff or (diff == min_diff and ratio[0] * ratio[1] > image_size):
            closest_ratio = ratio
            min_diff = diff
    
    return closest_ratio