def _strip_existing_semantic_index(content: str) -> str:
    lines = content.split('\n')
    semantic_index_start = None
    semantic_index_end = None
    
    for i, line in enumerate(lines):
        if line.startswith('## SEMANTIC INDEX'):
            semantic_index_start = i
        elif line.startswith('##') and not line.startswith('## SEMANTIC INDEX'):
            semantic_index_end = i
            break
    
    if semantic_index_start is not None:
        lines = lines[:semantic_index_start] + lines[semantic_index_end+1:]
    
    return '\n'.join(lines)