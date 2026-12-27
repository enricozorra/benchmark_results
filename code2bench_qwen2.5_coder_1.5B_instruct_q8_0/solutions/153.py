def sanitize_streamed_message_content(text: str) -> str:
    if not text:
        return text
    
    # Check for trailing JSON delimiters and remove them
    while text.endswith(('"', '"}', '" ]')):
        text = text[:-1]
    
    return text