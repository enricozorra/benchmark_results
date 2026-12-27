import re

def split_continuous_references(text: str) -> str:
    if text.count('[') == 1 and text.count(']') == 1 and ',' in text:
        return re.sub(r'\[(.*?)\]', r'[\1][', text).rstrip('[')
    else:
        return text