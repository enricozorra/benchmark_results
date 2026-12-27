from typing import List, Dict, Optional

def compute_method_ranks(
    data: List[Dict],
    selected_models: Optional[List[str]] = None,
    selected_data: Optional[List[str]] = None
) -> Dict[str, Dict[str, int]]:
    ranks = {}
    
    for metric in selected_data or [key for key in data[0] if key.endswith('_acc') and key != 'avg_acc']:
        model_ranks = {}
        
        for model in data:
            accuracy = float(model.get(metric + '_acc', 0))
            if model not in model_ranks:
                model_ranks[model] = 1
            else:
                model_ranks[model] += 1
        
        ranks[metric] = {model: rank for model, rank in sorted(model_ranks.items(), key=lambda x: -x[1])}
    
    return ranks