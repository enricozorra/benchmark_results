from typing import List

def _filter_invalid_triples(triples: List[List[str]]) -> List[List[str]]:
    valid_triples = set()
    for triple in triples:
        if len(triple) == 3 and all(isinstance(element, str) and element.strip() for element in triple):
            valid_triples.add(tuple(triple))
    return [list(triple) for triple in valid_triples]