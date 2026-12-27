from typing import List, Dict

def collect_all_selected_models(llm_configs: List[Dict]) -> List[str]:
    unique_models = set()
    for config in llm_configs:
        if 'models' in config:
            models = config['models'].split(',')
            for model in models:
                model = model.strip()
                if model:
                    unique_models.add(model)
    return list(unique_models)