import math

def format_size(bytes_size: int) -> str:
    if bytes_size == 0:
        return "0.0 B"
    
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    unit_index = math.floor(math.log2(bytes_size) / 10)
    scaled_size = bytes_size / (2 ** (unit_index * 10))
    
    return f"{scaled_size:.1f} {units[unit_index]}"