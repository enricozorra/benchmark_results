from typing import *
from collections import *

def _clean_content(content: str) -> str:
    lines = content.split('\n')
    cleaned_lines = [line.rstrip() for line in lines if line.strip()]
    return '\n'.join(cleaned_lines)