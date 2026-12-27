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
    in_section = False
    for line in content:
        if line == start_line:
            in_section = True
            result.append(line)
        elif line == end_line:
            in_section = False
            result.append(line)
        else:
            if in_section:
                result.extend([prefix + line + suffix])
            else:
                result.append(line)
    return result