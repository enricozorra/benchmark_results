from typing import List

def _collapse_repeated_lines(lines: List[str]) -> List[str]:
    if not lines:
        return []

    result = []
    current_line = lines[0]
    count = 1

    for line in lines[1:]:
        if line == current_line:
            count += 1
        else:
            if count > 1:
                result.append(f"{current_line} (Repeated {count} times)")
            else:
                result.append(current_line)
            current_line = line
            count = 1

    if count > 1:
        result.append(f"{current_line} (Repeated {count} times)")
    else:
        result.append(current_line)

    return result