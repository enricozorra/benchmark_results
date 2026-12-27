from typing import Dict, Any

def display_desc_to_display_path(display_desc: Dict[str, Any]) -> str:
    uri = ""
    if 'path' in display_desc:
        uri += display_desc['path']
    if 'display' in display_desc and 'path' in display_desc:
        uri += "#" + display_desc['display'].strip(':')
    if 'options_str' in display_desc:
        uri += "?" + display_desc['options_str']
    return uri