def extract_block_content(text: str, start_idx: int) -> str:
    stack = []
    block_content = ""
    
    for i in range(start_idx, len(text)):
        if text[i] == '{':
            stack.append(i)
        elif text[i] == '}':
            if not stack:
                return block_content
            else:
                block_content += text[stack.pop():i+1]
    
    return block_content