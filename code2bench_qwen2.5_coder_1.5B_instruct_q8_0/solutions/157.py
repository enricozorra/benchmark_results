from typing import *
from collections import *

def linear_warmup_schedule(
    step: int,
    warmup_steps: int,
    start_value: float,
    end_value: float,
) -> float:
    if warmup_steps < 0 or step < 0 or start_value < 0 or end_value <= 0 or start_value > end_value:
        raise ValueError("Invalid input values.")
    
    if step >= warmup_steps:
        return end_value
    
    return start_value + (end_value - start_value) * (step / warmup_steps)