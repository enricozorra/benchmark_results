from typing import Dict, Any

def format_improvement_safe(parent_metrics: Dict[str, Any], child_metrics: Dict[str, Any]) -> str:
    if not parent_metrics or not child_metrics:
        return ""

    improvements = []
    for metric, value in child_metrics.items():
        if isinstance(value, (int, float)) and metric in parent_metrics and isinstance(parent_metrics[metric], (int, float)):
            diff = value - parent_metrics[metric]
            improvements.append(f"{metric}={diff:+.4f}")

    return ", ".join(improvements)