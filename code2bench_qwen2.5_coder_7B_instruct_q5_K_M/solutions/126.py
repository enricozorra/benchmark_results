from typing import List, Union

def combine_nums(a: Union[int, str], b: Union[int, str]) -> List[List[Union[int, str]]]:
    results = []
    
    # Convert inputs to integers
    a = int(a)
    b = int(b)
    
    # Addition
    result_add = a + b
    equation_add = f"{a} + {b} = {result_add}"
    results.append([result_add, equation_add])
    
    # Multiplication
    result_mul = a * b
    equation_mul = f"{a} * {b} = {result_mul}"
    results.append([result_mul, equation_mul])
    
    # Subtraction
    if a > b:
        result_sub = a - b
        equation_sub = f"{a} - {b} = {result_sub}"
        results.append([result_sub, equation_sub])
    
    # Division
    if b != 0 and a % b == 0:
        result_div = a // b
        equation_div = f"{a} / {b} = {result_div}"
        results.append([result_div, equation_div])
    
    return results