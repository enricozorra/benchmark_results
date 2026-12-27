import re

def _is_gap_high_quality(gap: str) -> bool:
    gap = gap.strip()
    if len(gap) < 10:
        return False
    if re.search(r'\bgeneric\b', gap, re.IGNORECASE):
        return False
    words = gap.split()
    if len(words) < 3:
        return False
    return True