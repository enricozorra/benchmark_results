from typing import List

def git_submodules_under_thirdparty(ls_stage_lines: List[str]) -> List[str]:
    submodules = set()
    for line in ls_stage_lines:
        parts = line.split()
        if len(parts) >= 3 and parts[1] == '160000' and parts[2].startswith('thirdparty/'):
            submodule_path = parts[2]
            submodule_name = submodule_path.split('/')[1]
            submodules.add(submodule_name)
    return sorted(list(submodules))