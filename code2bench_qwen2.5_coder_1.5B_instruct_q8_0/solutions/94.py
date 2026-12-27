def align_first_line_to_second(code_string: str) -> str:
    lines = code_string.split('\n')
    if len(lines) < 2:
        return code_string
    
    first_non_empty_index = next((i for i, line in enumerate(lines) if line.strip()), None)
    second_non_empty_index = next((i for i, line in enumerate(lines) if line.strip()), None)
    
    if first_non_empty_index is None or second_non_empty_index is None:
        return code_string
    
    if first_non_empty_index == second_non_empty_index:
        return code_string
    
    first_line_indentation = len(lines[first_non_empty_index].strip())
    second_line_indentation = len(lines[second_non_empty_index].strip())
    
    if first_line_indentation < second_line_indentation:
        lines[first_non_empty_index] = ' ' * (second_line_indentation - first_line_indentation) + lines[first_non_empty_index]
    
    return '\n'.join(lines)