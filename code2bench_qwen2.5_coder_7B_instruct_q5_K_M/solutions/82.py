from typing import Dict, Any

def _extract_message_text(msg: Dict[str, Any]) -> str:
    content = msg.get('content')
    
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        formatted_parts = []
        for item in content:
            if item['type'] == 'text':
                formatted_parts.append(item['text'])
            elif item['type'] == 'image_url':
                formatted_parts.append('[IMAGE]')
        return ' '.join(formatted_parts)
    else:
        return str(content)