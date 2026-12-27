from typing import List, Optional

def match_size(image_size: List[List[int]], h: int, w: int) -> Optional[List[int]]:
    min_diff = float('inf')
    selected_size = None
    
    for size in image_size:
        width, height = size
        
        # Calculate the absolute difference between the maximum dimension and the target dimension
        diff1 = abs(max(width, height) - max(h, w))
        
        # Calculate the aspect ratio of the image size
        aspect_ratio = width / height if height != 0 else float('inf')
        
        # Calculate the absolute difference between the aspect ratio and the target dimensions
        diff2 = abs(aspect_ratio - (h / w) if h != 0 else float('inf'))
        
        # Update the minimum difference and selected size if a smaller difference is found
        if diff1 + diff2 < min_diff:
            min_diff = diff1 + diff2
            selected_size = size
    
    return selected_size