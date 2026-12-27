from typing import List

def CalculateAlpha(
    distances: List[float],
    fade_end: float = 10,
    fade_start: float = 30,
    max_fade_start: float = 150,
    max_fade_end: float = 170,
    verbose: bool = False,
) -> float:
    if not distances:
        return 0

    avg_distance = sum(distances) / len(distances)

    if avg_distance < fade_end:
        alpha = 0
    elif avg_distance < fade_start:
        alpha = int((avg_distance - fade_end) / (fade_start - fade_end) * 255)
    elif avg_distance < max_fade_start:
        alpha = 255
    elif avg_distance < max_fade_end:
        alpha = int(255 - (avg_distance - max_fade_start) / (max_fade_end - max_fade_start) * 255)
    else:
        alpha = 0

    if verbose:
        print(f"Average Distance: {avg_distance}, Alpha: {alpha}")

    return alpha