from typing import List

def validate_and_extract_os_classifiers(classifiers: List[str]) -> List[str]:
    valid_prefixes = {
        'Microsoft Windows',
        'POSIX Linux',
        'macOS',
        'Unix',
        'BSD',
        'Solaris',
        'Other OS',
        'OS Independent'
    }
    extracted_os_values = []
    for classifier in classifiers:
        if classifier.startswith('Operating System :: ') and classifier[21:] in valid_prefixes:
            extracted_os_values.append(classifier[21:])
    return extracted_os_values