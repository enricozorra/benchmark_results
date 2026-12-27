import re

def _strip_existing_semantic_index(content: str) -> str:
    pattern = r'## SEMANTIC INDEX.*?((?=\n##\s*(?!SEMANTIC INDEX)).*?)'
    return re.sub(pattern, '', content, flags=re.DOTALL).strip()