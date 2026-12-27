from typing import List

def digit_version(version_str: str) -> List[int]:
    result = []
    segments = version_str.split('.')
    for segment in segments:
        if 'rc' in segment:
            base, rc = map(int, segment.split('rc'))
            result.extend([base - 1, rc])
        else:
            result.append(int(segment))
    return result