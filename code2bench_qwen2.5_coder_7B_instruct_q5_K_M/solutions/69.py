from typing import List

def find_import_section_end(lines: List[str]) -> int:
    in_import_section = False
    for i, line in enumerate(lines):
        stripped_line = line.strip()
        if not stripped_line or stripped_line.startswith('#'):
            continue
        if stripped_line.startswith('import ') or \
           stripped_line.startswith('from ') or \
           stripped_line.startswith('sys.path.') or \
           stripped_line.startswith('load_dotenv('):
            in_import_section = True
        elif in_import_section:
            return i
    return 0