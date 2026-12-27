from typing import Dict, Any

def format_metrics_safe(metrics: Dict[str, Any]) -> str:
    if not metrics:
        return ""
    
    formatted_metrics = []
    for key, value in metrics.items():
        if isinstance(value, (int, float)):
            formatted_value = f"{value:.4f}"
        else:
            formatted_value = str(value)
        
        formatted_metrics.append(f"{key}={formatted_value}")
    
    return ", ".join(formatted_metrics)