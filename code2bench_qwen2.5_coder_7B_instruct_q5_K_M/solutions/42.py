def count_valid_tags(text: str, tag: str) -> int:
    open_tag = f"<{tag}>"
    close_tag = f"</{tag}>"
    count = 0
    stack = []
    
    for i in range(len(text)):
        if text[i:i+len(open_tag)] == open_tag:
            stack.append(i)
        elif text[i:i+len(close_tag)] == close_tag and stack:
            stack.pop()
            if not stack:
                count += 1
    
    return count