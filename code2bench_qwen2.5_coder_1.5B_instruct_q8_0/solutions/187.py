from typing import Optional

def format_media_duration(total_minutes: Optional[int]) -> str:
    if total_minutes is None:
        return "N/A"
    
    hours = total_minutes // 60
    minutes = total_minutes % 60
    
    if hours == 0:
        return f"{minutes} minutes"
    elif minutes == 0:
        return f"{hours} hour"
    else:
        return f"{hours} hour and {minutes} minutes"