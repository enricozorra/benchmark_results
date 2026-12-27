from typing import List

def get_gpu_num(model_name: str) -> int:
    gpu_counts = {
        "v100": [8],
        "a100": [8, 16],
        "t4": [4],
        "p100": [8],
        "gtx3090": [8],
        "rtx5000": [8, 16]
    }
    
    model_name = model_name.lower()
    for gpu_count in sorted(gpu_counts.keys(), reverse=True):
        if any(keyword in model_name for keyword in gpu_counts[gpu_count]):
            return gpu_count
    return 8