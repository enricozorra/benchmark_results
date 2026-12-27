from typing import List

def git_submodules_under_thirdparty(ls_stage_lines: List[str]) -> List[str]:
    submodule_names = set()
    for line in ls_stage_lines:
        if line.startswith('160000') and line.endswith('/'):
            submodule_name = line.split('/')[-2]
            submodule_names.add(submodule_name)
    return sorted(list(submodule_names))