from typing import List, Union

def syndrome_booleans(syndrome: List[Union[int, bool]], measurements: List[Union[int, bool]]) -> Union[int, bool]:
    result = measurements[0] if syndrome[0] else not measurements[0]
    for i in range(1, len(syndrome)):
        result &= (measurements[i] if syndrome[i] else not measurements[i])
    return result