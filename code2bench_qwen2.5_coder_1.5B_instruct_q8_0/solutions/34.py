import re

def find_box(pred_str: str) -> str:
    match = re.search(r'\{([^}]*)\}', pred_str)
    if match:
        return match.group(1)
    else:
        match = re.search(r'([^$]*)$', pred_str)
        if match:
            return match.group(1)
        else:
            return ""