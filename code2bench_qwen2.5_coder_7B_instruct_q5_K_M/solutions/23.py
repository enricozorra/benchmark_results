import re

def normalize_model_name(model: str) -> str:
    # Convert to lowercase
    model = model.lower()
    
    # Remove version numbers and dates
    model = re.sub(r'-\d{8}', '', model)
    model = re.sub(r'\s+', '-', model)
    
    # Replace hyphens with underscores if they are not between digits
    model = re.sub(r'(?<!\d)-', '_', model)
    model = re.sub(r'-(?!\d)', '_', model)
    
    return model.strip('-_')