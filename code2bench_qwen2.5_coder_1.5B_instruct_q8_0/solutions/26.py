from typing import List, Dict

def extract_locs_for_files(locs: List[str], file_names: List[str], keep_old_order: bool = False) -> Dict[str, List[str]]:
    result = {}
    for loc in locs:
        lines = loc.split('\n')
        for line in lines:
            if line.startswith('file'):
                file_name = line.split()[1]
                if file_name in file_names:
                    if keep_old_order:
                        if file_name not in result:
                            result[file_name] = []
                        result[file_name].append(line)
                    else:
                        if file_name not in result:
                            result[file_name] = []
                        result[file_name].insert(0, line)
    return result