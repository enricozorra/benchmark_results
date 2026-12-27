from typing import List, Tuple

def seconds_to_time_string(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("The number of seconds must be a non-negative integer.")
    
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    time_components: List[str] = []
    
    if hours > 0:
        time_components.append(f"{hours} hr{'s' if hours > 1 else ''}")
    if minutes > 0:
        time_components.append(f"{minutes} min{'s' if minutes > 1 else ''}")
    if secs > 0 or not time_components:
        time_components.append(f"{secs} sec{'s' if secs > 1 else ''}")
    
    return ', '.join(time_components)