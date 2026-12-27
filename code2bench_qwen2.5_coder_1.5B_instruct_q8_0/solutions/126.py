from typing import List, Union

def combine_nums(a: Union[int, str], b: Union[int, str]) -> List[List[Union[int, str]]]:
    a = int(a)
    b = int(b)
    
    operations = [
        [a + b, f"{a} + {b}"],
        [a * b, f"{a} * {b}"],
        [a - b, f"{a} - {b}"]
    ]
    
    if b != 0:
        operations.append([a / b, f"{a} / {b}"])
    
    return operations