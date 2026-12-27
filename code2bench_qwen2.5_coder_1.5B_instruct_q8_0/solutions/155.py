from typing import Optional

def extract_examples_section(docstring: Optional[str]) -> Optional[str]:
    if not docstring:
        return None
    
    examples_section = []
    lines = docstring.split('\n')
    
    for line in lines:
        if line.strip().startswith('Examples:'):
            break
        elif line.strip():
            examples_section.append(line)
    
    if not examples_section:
        return None
    
    return '\n'.join(examples_section)