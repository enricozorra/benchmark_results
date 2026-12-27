def human_count(n: int) -> str:
    if n < 1000:
        return str(n)
    suffixes = ['K', 'M', 'B', 'T']
    scale = 0
    while abs(n) >= 1000 and scale < len(suffixes):
        n /= 1000.0
        scale += 1
    return f"{n:.2f}{suffixes[scale]}"