from typing import Dict, List

def functionParams(args: Dict[str, str], vars: List[str]) -> Dict[str, str]:
    result = {}
    for var in vars:
        if var in args:
            result[var] = args[var]
        else:
            try:
                index = int(var) - 1
                result[var] = args[index]
            except ValueError:
                result[var] = ""
    return result