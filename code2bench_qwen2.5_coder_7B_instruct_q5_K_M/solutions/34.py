import re

def find_box(pred_str: str) -> str:
    # Find the position of 'boxed' keyword
    boxed_index = pred_str.find('boxed')
    if boxed_index == -1:
        return ""
    
    # Extract content after 'boxed'
    content = pred_str[boxed_index + len('boxed'):]
    
    # Case 1: Content is enclosed in curly braces
    match = re.match(r'\s*\{([^{}]*)\}', content)
    if match:
        return match.group(1).strip()
    
    # Case 2: Content is not enclosed in curly braces
    end_index = min(content.find('$'), len(content))
    return content[:end_index].strip()