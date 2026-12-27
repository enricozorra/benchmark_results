import re

def parse_interval(interval) -> int:
    if isinstance(interval, int):
        return interval
    
    match = re.match(r'(\d+)([hmsd])', interval)
    if not match:
        raise ValueError("Invalid interval format")
    
    number, unit = match.groups()
    number = int(number)
    
    if unit == 'h':
        return number * 3600
    elif unit == 'm':
        return number * 60
    elif unit == 's':
        return number
    elif unit == 'd':
        return number * 86400
    else:
        raise ValueError("Unsupported unit")