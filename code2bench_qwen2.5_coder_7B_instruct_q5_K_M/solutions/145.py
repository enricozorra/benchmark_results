import re

def remove_consecutive_t(input_str: str) -> str:
    return re.sub(r't{3,}', '', input_str)