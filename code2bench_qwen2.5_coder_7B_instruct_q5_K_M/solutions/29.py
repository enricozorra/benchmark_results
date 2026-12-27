from typing import List, Optional

def match_size(image_size: List[List[int]], h: int, w: int) -> Optional[List[int]]:
    best_match = None
    min_diff = float('inf')
    
    for size in image_size:
        width, height = size
        max_dimension = max(width, height)
        target_max_dimension = max(h, w)
        
        dimension_diff = abs(max_dimension - target_max_dimension)
        aspect_ratio_diff = abs((width / height) - (w / h))
        
        if dimension_diff < min_diff or (dimension_diff == min_diff and aspect_ratio_diff < (best_match[2] if best_match else float('inf'))):
            min_diff = dimension_diff
            best_match = (width, height, aspect_ratio_diff)
    
    return best_match if best_match else None