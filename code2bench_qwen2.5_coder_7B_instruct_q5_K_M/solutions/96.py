from typing import Dict, Any

def _compute_duration(metrics: Dict[str, Any]) -> float:
    wall_clock_duration = metrics.get("wall_clock_duration")
    if wall_clock_duration is not None and isinstance(wall_clock_duration, (int, float)):
        return wall_clock_duration

    total_duration = 0.0
    for key, value in metrics.items():
        if key.endswith("_duration") and isinstance(value, (int, float)):
            total_duration += value

    return total_duration