from typing import List

def validate_and_extract_os_classifiers(classifiers: List[str]) -> List[str]:
    valid_prefixes = ['Operating System :: ', 'OS Independent']
    extracted_os_values = []
    
    for classifier in classifiers:
        if any(prefix in classifier for prefix in valid_prefixes):
            extracted_os_values.append(classifier.split(':: ')[1])
    
    return extracted_os_values