from typing import Union

def format_timer(secs: float) -> str:
    if secs < 0:
        return ""
    
    if secs >= 86400:
        days = int(secs // 86400)
        return f"{days} day{'s' if days != 1 else ''}"
    elif secs >= 3600:
        hours = int(secs // 3600)
        return f"{hours} hr{'s' if hours != 1 else ''}"
    elif secs >= 60:
        minutes = int(secs // 60)
        return f"{minutes} min{'s' if minutes != 1 else ''}"
    else:
        return "0 secs"