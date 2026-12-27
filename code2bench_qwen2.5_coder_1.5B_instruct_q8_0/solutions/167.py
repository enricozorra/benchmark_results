from typing import List, Tuple

def increment_version(old_version: List[str], increment: Tuple[int, ...]) -> List[str]:
    new_version = old_version[:]
    for i in range(len(increment)):
        if increment[i] > 0:
            new_version[i] = '0'
            for j in range(i + 1, len(new_version)):
                new_version[j] = '0'
            new_version[i] = str(int(new_version[i]) + increment[i])
    return new_version