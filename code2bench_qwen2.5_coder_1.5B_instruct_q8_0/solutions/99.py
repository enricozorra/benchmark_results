def format_bytes_to_human_readable(bytes: int) -> str:
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    for i in range(len(units)):
        if bytes >= 1024 ** (i + 1):
            return f"{bytes / 1024 ** (i + 1):.2f} {units[i]}"
    return "0 B"