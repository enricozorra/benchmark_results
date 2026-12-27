from typing import Dict

def analyze_content(markdown_content: str) -> Dict[str, Any]:
    lines = markdown_content.count('\n') + 1
    words = len(markdown_content.split())
    headers = markdown_content.count('#')
    lists = markdown_content.count('-') + markdown_content.count('*')
    tables = markdown_content.count('|')
    links = markdown_content.count('[')
    
    if tables > 10:
        return {'lines': lines, 'words': words, 'headers': headers, 'lists': lists, 'tables': tables, 'type': 'structured_data'}
    elif headers > 5:
        return {'lines': lines, 'words': words, 'headers': headers, 'lists': lists, 'tables': tables, 'type': 'document'}
    elif lists > 5:
        return {'lines': lines, 'words': words, 'headers': headers, 'lists': lists, 'tables': tables, 'type': 'list_content'}
    else:
        return {'lines': lines, 'words': words, 'headers': headers, 'lists': lists, 'tables': tables, 'type': 'text'}