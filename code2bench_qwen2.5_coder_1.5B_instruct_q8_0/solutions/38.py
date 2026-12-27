from typing import List

def digit_version(version_str: str) -> List[int]:
    result = []
    segments = version_str.split('.')
    
    for segment in segments:
        if 'rc' in segment:
            base, rc_num = segment.rsplit('rc', 1)
            base = int(base) - 1
            result.extend([base, int(rc_num)])
        else:
            result.append(int(segment))
    
    return result