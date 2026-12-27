import shlex

def enquote_executable(executable: str) -> str:
    if executable.startswith('/usr/bin/env'):
        parts = executable.split(' ', 1)
        return f"{parts[0]} \"{parts[1]}\""
    else:
        return shlex.quote(executable)