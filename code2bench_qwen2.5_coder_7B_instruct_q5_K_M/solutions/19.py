from typing import List

def find_closest_aspect_ratio(aspect_ratio: float, target_ratios: List[List[int]], width: int, height: int) -> List[int]:
    closest_ratio = None
    min_diff = float('inf')
    
    for ratio in target_ratios:
        target_aspect_ratio = ratio[0] / ratio[1]
        diff = abs(aspect_ratio - target_aspect_ratio)
        
        if diff < min_diff or (diff == min_diff and ratio[0] * height > width * ratio[1]):
            min_diff = diff
            closest_ratio = ratio
    
    return closest_ratio