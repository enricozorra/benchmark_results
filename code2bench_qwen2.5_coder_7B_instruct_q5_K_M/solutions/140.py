from typing import List

def get_replaced_content(
    content: List[str],
    extras_list: List[str],
    start_line: str,
    end_line: str,
    prefix: str,
    suffix: str,
    add_empty_lines: bool,
) -> List[str]:
    result = []
    insert_mode = False
    for line in content:
        if line == start_line:
            insert_mode = True
            if add_empty_lines:
                result.append('')
        if insert_mode:
            for extra in extras_list:
                result.append(f"{prefix}{extra}{suffix}")
        if line == end_line:
            insert_mode = False
            if add_empty_lines:
                result.append('')
        result.append(line)
    return result