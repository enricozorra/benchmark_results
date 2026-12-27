from typing import List

def validate_and_extract_accelerator_classifiers(classifiers: List[str]) -> List[str]:
    valid_accelerators = {
        "GPU :: NVIDIA CUDA",
        "GPU :: AMD ROCm",
        "GPU :: Intel Arc",
        "NPU :: Huawei Ascend",
        "GPU :: Apple Metal"
    }
    
    accelerator_classifiers = [classifier.replace("Environment :: ", "") for classifier in classifiers if classifier.startswith("Environment :: ") and classifier.replace("Environment :: ", "") in valid_accelerators]
    
    return accelerator_classifiers