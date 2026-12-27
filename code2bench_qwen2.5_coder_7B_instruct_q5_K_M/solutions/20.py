from typing import List, Dict, Optional

def compute_method_ranks(
    data: List[Dict],
    selected_models: Optional[List[str]] = None,
    selected_data: Optional[List[str]] = None
) -> Dict[str, Dict[str, int]]:
    if selected_data is None:
        selected_data = [key for key in data[0].keys() if key.endswith('_acc') and key != 'avg_acc']
    
    result = {}
    for metric in selected_data:
        model_accuracies = {item['model']: item[metric] for item in data}
        sorted_models = sorted(model_accuracies.items(), key=lambda x: x[1], reverse=True)
        rank = 1
        ranks = {}
        for i, (model, accuracy) in enumerate(sorted_models):
            if model not in selected_models and selected_models is not None:
                continue
            if i > 0 and sorted_models[i][1] == sorted_models[i-1][1]:
                ranks[model] = rank
            else:
                ranks[model] = rank
                rank += 1
        result[metric] = ranks
    
    return result