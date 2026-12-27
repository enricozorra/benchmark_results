from typing import Optional

def format_media_duration(total_minutes: Optional[int]) -> str:
    if total_minutes is None:
        return "N/A"
    if not isinstance(total_minutes, int) or total_minutes < 0:
        raise ValueError("total_minutes must be a non-negative integer")
    
    hours = total_minutes // 60
    minutes = total_minutes % 60
    
    if hours == 0 and minutes == 0:
        return "0 minutes"
    elif hours == 0:
        return f"{minutes} minute{'s' if minutes != 1 else ''}"
    elif minutes == 0:
        return f"{hours} hour{'s' if hours != 1 else ''}"
    else:
        return f"{hours} hour{'s' if hours != 1 else ''} and {minutes} minute{'s' if minutes != 1 else ''}"