from typing import *
from collections import *

def shquote(arg: str) -> str:
    if any(c in arg for c in ('"', "'", '\\', '#')):
        return repr(arg)
    else:
        return arg