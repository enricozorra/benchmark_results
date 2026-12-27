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

    average_distance = sum(distances) / len(distances)

    if average_distance < fade_end:
        alpha = 0
    elif average_distance <= fade_start:
        alpha = int((average_distance - fade_end) * (255 / (fade_start - fade_end)))
    elif average_distance <= max_fade_start:
        alpha = 255
    elif average_distance <= max_fade_end:
        alpha = int((max_fade_end - average_distance) * (255 / (max_fade_end - max_fade_start)))
    else:
        alpha = 0

    if verbose:
        print(f"Average distance: {average_distance}, Alpha value: {alpha}")

    return alpha