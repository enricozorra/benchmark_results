from typing import List

def remove_unindented_lines(
    code: str, protect_before: str, exceptions: List[str], trim_tails: List[str]
) -> str:
    lines = code.split('\n')
    protected_mode = False
    result = []
    
    for line in lines:
        if protect_before in line:
            protected_mode = True
        
        if any(line.startswith(exception) for exception in exceptions):
            protected_mode = True
        
        if any(line.startswith(trim_tail) for trim_tail in trim_tails):
            break
        
        if not line.strip() or (protected_mode and line.strip()):
            result.append(line)
    
    return '\n'.join(result)