from typing import *
from collections import *

def _fix_fracs(string: str) -> str:
    return string.replace(r'\\frac', r'\\frac{}{}')