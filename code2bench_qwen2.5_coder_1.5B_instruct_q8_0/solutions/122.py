from typing import List

def _filter_invalid_triples(triples: List[List[str]]) -> List[List[str]]:
    valid_triples = []
    for triple in triples:
        if len(triple) != 3 or any(not isinstance(element, str) or element.strip() == "" for element in triple):
            continue
        valid_triples.append(list(map(str, triple)))
    return list(set(valid_triples))