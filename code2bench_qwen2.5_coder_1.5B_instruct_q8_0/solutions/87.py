from typing import *
from pathlib import *

def enquote_executable(executable: str) -> str:
    if executable.startswith('/usr/bin/env'):
        return f'/usr/bin/env {executable[9:]}'
    else:
        return f'"{executable}"'