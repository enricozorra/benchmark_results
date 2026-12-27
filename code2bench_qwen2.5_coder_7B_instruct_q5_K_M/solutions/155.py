from typing import Optional

def extract_examples_section(docstring: Optional[str]) -> Optional[str]:
    if not docstring:
        return None

    lines = docstring.split('\n')
    examples_section = []
    collecting = False

    for line in lines:
        stripped_line = line.strip()
        if stripped_line.startswith('Examples:'):
            collecting = True
        elif collecting and stripped_line and not stripped_line.endswith(':'):
            examples_section.append(line)
        elif collecting:
            break

    return '\n'.join(examples_section) if examples_section else None