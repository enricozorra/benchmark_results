from typing import Dict, Any

def _compute_duration(metrics: Dict[str, Any]) -> float:
    total_duration = 0.0
    for key, value in metrics.items():
        if isinstance(value, (int, float)):
            total_duration += value
    return total_duration