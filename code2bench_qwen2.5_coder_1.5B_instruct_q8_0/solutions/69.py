from typing import List

def find_import_section_end(lines: List[str]) -> int:
    import_start = None
    for i, line in enumerate(lines):
        if line.strip().startswith(('import ', 'from ', 'sys.path.', 'load_dotenv(')):
            import_start = i
        elif not line.strip() and import_start is not None:
            return i + 1
    return 0