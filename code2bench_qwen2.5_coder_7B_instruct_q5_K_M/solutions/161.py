from typing import List

def chunk_sentences(
    sentences: List[str], max_chunk_size: int, overlap_sentences: int
) -> List[str]:
    if not sentences:
        return []

    chunks = []
    current_chunk = ""
    start_index = 0

    while start_index < len(sentences):
        end_index = start_index + max_chunk_size
        chunk = " ".join(sentences[start_index:end_index])
        
        if overlap_sentences > 0 and start_index > 0:
            overlap_text = " ".join(sentences[-overlap_sentences:])
            chunk = overlap_text + " " + chunk
        
        chunks.append(chunk)
        start_index += max_chunk_size - overlap_sentences

    return chunks