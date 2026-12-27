from typing import *
from collections import *

def replace_symbols(text: str, lang: str = "en") -> str:
    replacements = {
        "en": {";": ",", "-": "_", ":": ".", "&": "and", "'": ""},
        "fr": {";": ",", "-": "-", ":": ".", "&": "et", "'": ""},
        "pt": {";": ",", "-": "-", ":": ".", "&": "e", "'": ""},
        "ca": {";": ",", "-": "_", ":": ".", "&": "and", "'": ""},
        "es": {";": ",", "-": "-", ":": ".", "&": "y", "'": ""}
    }
    
    if lang not in replacements:
        raise ValueError(f"Unsupported language: {lang}")
    
    for symbol, replacement in replacements[lang].items():
        text = text.replace(symbol, replacement)
    
    return text