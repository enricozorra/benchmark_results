from typing import List

def wrap_text_for_svg(text: str, max_width: int = 80) -> List[str]:
    lines = []
    current_line = ""
    for char in text:
        if len(current_line) + len(char) <= max_width:
            current_line += char
        else:
            lines.append(current_line)
            current_line = char
    lines.append(current_line)  # Add the last line
    return lines