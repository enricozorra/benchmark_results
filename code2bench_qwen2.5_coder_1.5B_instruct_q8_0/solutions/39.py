import re

def split_continuous_references(text: str) -> str:
    if '[' not in text or ']' not in text or text.count('[') != 1 or text.count(']') != 1 or ',' not in text[text.index('['):text.index(']')+1]:
        return text
    else:
        pattern = r'\[(.*?)\]'
        matches = re.findall(pattern, text)
        return '[{}]'.format(', '.join(matches))