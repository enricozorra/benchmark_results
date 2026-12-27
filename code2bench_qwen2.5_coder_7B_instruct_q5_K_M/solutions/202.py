from typing import List

def _parse_keywords_fallback(response: str) -> List[str]:
    keywords = []
    for line in response.split('\n'):
        line = line.strip()
        if not line:
            continue
        if line.startswith('-') or line.startswith('*') or line.startswith('•'):
            line = line[1:].strip()
        if line.isdigit() + '.' in line[:2]:
            continue
        line = line.strip('"\'')
        if line:
            keywords.append(line)
        if len(keywords) >= 10:
            break
    return keywords