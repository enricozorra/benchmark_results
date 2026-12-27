from typing import List, Union

def syndrome_booleans(syndrome: List[Union[int, bool]], measurements: List[Union[int, bool]]) -> Union[int, bool]:
    result = measurements[0]
    for i in range(1, len(syndrome)):
        if syndrome[i] == 0 or syndrome[i] == False:
            result &= ~measurements[i]
        else:
            result &= measurements[i]
    return result