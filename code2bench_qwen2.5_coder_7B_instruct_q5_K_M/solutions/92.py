from typing import List

def format_index_ranges(indices: List[int]) -> str:
    if not indices:
        return ""
    
    result = []
    start = end = indices[0]
    
    for i in range(1, len(indices)):
        if indices[i] == end + 1:
            end = indices[i]
        else:
            if start == end:
                result.append(str(start))
            else:
                result.append(f"{start}-{end}")
            start = end = indices[i]
    
    if start == end:
        result.append(str(start))
    else:
        result.append(f"{start}-{end}")
    
    return ",".join(result)