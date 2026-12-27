def extract_block_content(text: str, start_idx: int) -> str:
    if text[start_idx] != '{':
        return ""
    
    open_braces = 1
    end_idx = start_idx + 1
    
    while end_idx < len(text):
        if text[end_idx] == '{':
            open_braces += 1
        elif text[end_idx] == '}':
            open_braces -= 1
        
        if open_braces == 0:
            break
        
        end_idx += 1
    
    return text[start_idx:end_idx + 1] if open_braces == 0 else ""