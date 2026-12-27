def _format_file_size(size_bytes: int) -> str:
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    for i in range(len(units)):
        if size_bytes < 1024 or i == len(units) - 1:
            return f"{size_bytes:.1f} {units[i]}"
        size_bytes /= 1024