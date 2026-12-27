import re

def time_str_to_secs(time_str: str = None) -> int:
    if not time_str:
        return 0
    
    # Remove underscores and split the string into number and unit parts
    cleaned_str = time_str.replace('_', '')
    match = re.match(r'(\d+)\s*(sec|min|hrs)', cleaned_str)
    
    if not match:
        return 0
    
    num, unit = match.groups()
    num = int(num)
    
    # Convert the number to seconds based on the unit
    if unit == 'sec':
        return num
    elif unit == 'min':
        return num * 60
    elif unit == 'hrs':
        return num * 3600
    
    return 0