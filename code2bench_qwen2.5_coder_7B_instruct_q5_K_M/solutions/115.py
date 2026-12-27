import Levenshtein

def calculate_diff_rate(text1: str, text2: str) -> float:
    max_length = max(len(text1), len(text2))
    if max_length == 0:
        return 0.0
    edit_distance = Levenshtein.distance(text1, text2)
    return edit_distance / max_length