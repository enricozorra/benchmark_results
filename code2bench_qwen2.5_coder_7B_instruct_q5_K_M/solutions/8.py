import re

def fuzzy_match(prediction: str, reference: str) -> bool:
    if prediction == reference:
        return True
    
    # Parentheses match
    if re.match(r'^\((.*?)\)$', prediction):
        prediction = re.sub(r'^\(|\)$', '', prediction)
    if re.match(r'^\((.*?)\)$', reference):
        reference = re.sub(r'^\(|\)$', '', reference)
    
    # Number match
    try:
        pred_float = float(prediction)
        ref_float = float(reference)
        if pred_float == ref_float:
            return True
    except ValueError:
        pass
    
    # Quote match
    prediction = prediction.replace("'", "")
    reference = reference.replace("'", "")
    
    # Bracket match
    if re.match(r'^\[(.*?)\]$', prediction):
        prediction = re.sub(r'^\[|\]$', '', prediction)
    if re.match(r'^\[(.*?)\]$', reference):
        reference = re.sub(r'^\[|\]$', '', reference)
    
    # Question mark match
    if prediction.endswith('?'):
        prediction = prediction[:-1]
    if reference.endswith('?'):
        reference = reference[:-1]
    
    return prediction == reference