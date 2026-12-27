from typing import List

def _parse_keywords_fallback(response: str) -> List[str]:
    keywords = []
    for line in response.split('\n'):
        # Strip leading and trailing whitespace
        line = line.strip()
        
        # Remove leading dashes, asterisks, or bullet points
        if line.startswith('-') or line.startswith('*') or line.startswith('•'):
            continue
        
        # Skip lines that start with numbered lists (e.g., "1.", "2.", etc.)
        if line.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')):
            continue
        
        # Strip surrounding single or double quotes
        if line[0] in ('"', "'"):
            line = line[1:-1]
        
        # Add the keyword to the list if it is non-empty
        if line:
            keywords.append(line)
    
    # Truncate the list to the first 10 keywords
    return keywords[:10]