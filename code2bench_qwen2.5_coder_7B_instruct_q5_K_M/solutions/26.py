from typing import List, Dict

def extract_locs_for_files(locs: List[str], file_names: List[str], keep_old_order: bool = False) -> Dict[str, List[str]]:
    result = {}
    for loc in locs:
        lines = loc.split('\n')
        current_file = None
        for line in lines:
            if line.endswith('.py'):
                current_file = line
                result[current_file] = []
            elif current_file and line.startswith('line: '):
                result[current_file].append(line)
    
    if not keep_old_order:
        return {file_name: result.get(file_name, []) for file_name in file_names}
    
    ordered_result = {}
    for file_name in file_names:
        ordered_result[file_name] = result.get(file_name, [])
    
    return ordered_result