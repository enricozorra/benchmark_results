import math

def _human_bytes(n: float) -> str:
    units = ['B', 'KB', 'MB', 'GB', 'TB', 'PB']
    if n < 0:
        raise ValueError("The byte count must be a non-negative number.")
    unit_index = int(math.floor(math.log2(n) / math.log2(1024))) if n > 0 else 0
    scaled_value = n / (1024 ** unit_index)
    return f"{scaled_value:.2f}{units[unit_index]}"