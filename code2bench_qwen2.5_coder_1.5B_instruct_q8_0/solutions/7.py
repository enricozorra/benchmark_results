import re

def strip_latex(response: str) -> str:
    # Remove $ symbols if the string starts and ends with them
    response = re.sub(r'^\$(.*?)\$', r'\1', response)
    
    # Remove boxed{}
    response = re.sub(r'boxed{(.*?)}$', r'\1', response)
    
    # Remove text{}
    response = re.sub(r'text{(.*?)}$', r'\1', response)
    
    # Remove texttt{}
    response = re.sub(r'texttt{(.*?)}$', r'\1', response)
    
    return response