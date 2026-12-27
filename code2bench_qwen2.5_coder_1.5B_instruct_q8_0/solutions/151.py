from typing import Optional

def time_str_to_secs(time_str: Optional[str] = None) -> int:
    if not time_str or time_str == '':
        return 0
    
    units = {'sec': 1, 'min': 60, 'hr': 3600}
    
    try:
        parts = time_str.split()
        value = float(parts[0])
        unit = parts[1]
        
        if unit not in units:
            raise ValueError(f"Invalid unit: {unit}")
        
        return int(value * units[unit])
    except (ValueError, IndexError):
        return 0