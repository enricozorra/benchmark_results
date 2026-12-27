import re

def shquote(arg: str) -> str:
    if re.search(r'[\'"\\# ]', arg):
        return repr(arg)
    else:
        return arg