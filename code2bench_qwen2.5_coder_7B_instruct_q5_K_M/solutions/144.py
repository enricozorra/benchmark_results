import re

def replace_symbols(text: str, lang: str = "en") -> str:
    replacements = {
        "en": {";": "", "-": " ", ":": " ", "&": " and ", "'": ""},
        "fr": {";": "", "-": " ", ":": " ", "&": " et ", "'": ""},
        "pt": {";": "", "-": " ", ":": " ", "&": " e ", "'": ""},
        "ca": {";": "", "-": " ", ":": " ", "&": " i ", "'": ""},
        "es": {";": "", "-": " ", ":": " ", "&": " y ", "'": ""}
    }
    
    if lang in replacements:
        for old, new in replacements[lang].items():
            text = re.sub(re.escape(old), new, text)
    
    return text