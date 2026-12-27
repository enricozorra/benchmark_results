from typing import List

def validate_and_extract_accelerator_classifiers(classifiers: List[str]) -> List[str]:
    valid_accelerators = [
        "GPU :: NVIDIA CUDA",
        "GPU :: AMD ROCm",
        "GPU :: Intel Arc",
        "NPU :: Huawei Ascend",
        "GPU :: Apple Metal"
    ]
    
    extracted_valid_classifiers = [classifier.replace("Environment :: ", "") for classifier in classifiers if classifier.startswith("Environment :: ") and classifier in valid_accelerators]
    
    return extracted_valid_classifiers