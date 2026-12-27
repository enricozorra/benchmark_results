import re

def sanitize_streamed_message_content(text: str) -> str:
    if not text:
        return text
    
    # Remove trailing JSON delimiters
    sanitized_text = re.sub(r'[",\]}]$', '', text)
    
    return sanitized_text