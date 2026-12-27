def format_duration(duration_seconds: float) -> str:
    if duration_seconds < 0:
        return "0ms"

    total_ms = int(duration_seconds * 1000)

    if total_ms < 1000:
        return f"{total_ms}ms"

    hours = int(duration_seconds // 3600)
    minutes = int((duration_seconds % 3600) // 60)
    seconds = duration_seconds % 60

    time_parts = []

    if hours > 0:
        time_parts.append(f"{hours}h")

    if minutes > 0:
        time_parts.append(f"{minutes}m")

    if seconds > 0:
        if duration_seconds < 10 and seconds != int(seconds):
            time_parts.append(f"{seconds:.1f}s")
        else:
            time_parts.append(f"{int(seconds)}s")

    if not time_parts:
        return "0ms"

    return "".join(time_parts)