import math

def _format_file_size(size_bytes: int) -> str:
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    if size_bytes == 0:
        return "0 B"
    unit_index = min(int(math.log2(size_bytes)) // 10, len(units) - 1)
    scaled_size = size_bytes / (1024 ** unit_index)
    return f"{scaled_size:.1f} {units[unit_index]}"