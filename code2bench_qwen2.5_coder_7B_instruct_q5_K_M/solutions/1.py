from typing import List, Dict

def collect_all_selected_models(llm_configs: List[Dict]) -> List[str]:
    unique_models = set()
    ordered_models = []

    for config in llm_configs:
        models_str = config.get('models')
        if models_str:
            models = [model.strip() for model in models_str.split(',')]
            for model in models:
                if model and model not in unique_models:
                    unique_models.add(model)
                    ordered_models.append(model)

    return ordered_models