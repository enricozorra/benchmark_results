from typing import Dict, List

def functionParams(args: Dict[str, str], vars: List[str]) -> Dict[str, str]:
    result = {}
    for var in vars:
        if var in args:
            result[var] = args[var]
        elif str(len(result) + 1) in args:
            result[var] = args[str(len(result) + 1)]
        else:
            result[var] = ""
    return result