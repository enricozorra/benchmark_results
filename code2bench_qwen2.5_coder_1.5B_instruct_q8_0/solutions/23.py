from typing import *
from collections import *

def normalize_model_name(model: str) -> str:
    model = model.lower()
    if '-' in model:
        parts = model.split('-')
        for i, part in enumerate(parts):
            if i == 0 and part.isdigit():
                continue
            elif i > 0 and not part.isdigit():
                break
        else:
            return '-'.join(parts)
    return model