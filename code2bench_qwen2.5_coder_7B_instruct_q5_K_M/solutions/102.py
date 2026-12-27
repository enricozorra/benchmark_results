from typing import Dict, Any

def display_desc_to_display_path(display_desc: Dict[str, Any]) -> str:
    path = display_desc.get('path', '')
    display = display_desc.get('display', '').lstrip(':')
    options_str = display_desc.get('options_str', '')

    uri_parts = []
    if path:
        uri_parts.append(path)
    if display:
        uri_parts.append(f'#{display}')
    if options_str:
        uri_parts.append(f'?{options_str}')

    return ''.join(uri_parts)