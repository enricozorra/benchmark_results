from typing import List

def _format_models(models: List[str]) -> str:
    if not models:
        return "No models"
    elif len(models) == 1:
        return models[0]
    elif len(models) == 2 or len(models) == 3:
        formatted = "\n".join(f"- {model}" for model in models)
        return formatted
    else:
        first_two = "\n".join(f"- {model}" for model in models[:2])
        remaining_count = len(models[2:])
        return f"{first_two}\n{remaining_count} more models"