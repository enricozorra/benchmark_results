from typing import Dict, Any

def format_improvement_safe(parent_metrics: Dict[str, Any], child_metrics: Dict[str, Any]) -> str:
    improvements = []
    for metric in parent_metrics.keys():
        if metric in child_metrics and isinstance(child_metrics[metric], (int, float)):
            diff = child_metrics[metric] - parent_metrics[metric]
            improvements.append(f"{metric}={+diff:.4f}")
    return ', '.join(improvements)