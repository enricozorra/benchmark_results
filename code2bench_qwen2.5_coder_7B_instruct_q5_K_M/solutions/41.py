from typing import List

def create_chunks(text: str, n: int) -> List[str]:
    chunks = []
    i = 0
    while i < len(text):
        j = min(i + int(1.2 * n), len(text))
        while j > i + int(0.8 * n):
            chunk = text[i:j]
            if chunk.endswith(".") or chunk.endswith("\n"):
                break
            j -= 1
        if j == i + int(0.8 * n):
            j = min(i + n, len(text))
        chunks.append(text[i:j])
        i = j
    return chunks