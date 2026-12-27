from typing import List

def format_index_ranges(indices: List[int]) -> str:
    if not indices:
        return ""
    
    ranges = []
    start = indices[0]
    
    for i in range(1, len(indices)):
        if indices[i] == indices[i - 1] + 1:
            continue
        else:
            if start == indices[i - 1]:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}-{indices[i - 1]}")
            start = indices[i]
    
    if start == indices[-1]:
        ranges.append(str(start))
    else:
        ranges.append(f"{start}-{indices[-1]}")
    
    return ",".join(ranges)