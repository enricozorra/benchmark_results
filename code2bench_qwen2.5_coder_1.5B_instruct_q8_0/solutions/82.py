from typing import Dict, Any

def _extract_message_text(msg: Dict[str, Any]) -> str:
    if isinstance(msg['content'], list):
        text_parts = []
        for item in msg['content']:
            if 'type' in item and item['type'] == 'text':
                text_parts.append(item['text'])
            elif 'type' in item and item['type'] == 'image_url':
                text_parts.append('[IMAGE]')
        return ' '.join(text_parts)
    else:
        return str(msg['content'])