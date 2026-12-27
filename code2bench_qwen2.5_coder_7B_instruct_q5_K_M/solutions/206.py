from typing import List

def _format_models(models: List[str]) -> str:
    if not models:
        return "No models"
    elif len(models) == 1:
        return models[0]
    elif len(models) <= 3:
        return "\n".join(f"- {model}" for model in models)
    else:
        return f"- {models[0]}\n- {models[1]}\nAnd {len(models) - 2} more"