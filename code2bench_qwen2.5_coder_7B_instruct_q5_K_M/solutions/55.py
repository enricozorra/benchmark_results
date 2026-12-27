from typing import List, Dict

def get_gpu_num(model_name: str) -> int:
    gpu_mapping: Dict[int, List[str]] = {
        8: ['default', 'standard'],
        4: ['half', 'quarter'],
        2: ['tiny', 'mini']
    }
    
    model_name = model_name.lower()
    
    for gpu_count, keywords in sorted(gpu_mapping.items(), reverse=True):
        if any(keyword in model_name for keyword in keywords):
            return gpu_count
    
    return 8