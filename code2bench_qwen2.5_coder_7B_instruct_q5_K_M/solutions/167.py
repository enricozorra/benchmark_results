from typing import List, Tuple

def increment_version(old_version: List[str], increment: Tuple[int, ...]) -> List[str]:
    version_parts = list(map(int, old_version))
    for i in range(len(increment)):
        if increment[i] == 1:
            version_parts[i] += 1
            for j in range(i + 1, len(version_parts)):
                version_parts[j] = 0
    return list(map(str, version_parts))