import re

def strip_latex(response: str) -> str:
    # Remove texttt{} if present and the string ends with }
    response = re.sub(r'texttt\{.*?\}', '', response)
    # Remove text{} if present and the string ends with }
    response = re.sub(r'text\{.*?\}', '', response)
    # Remove boxed{} if present and the string ends with }
    response = re.sub(r'boxed\{.*?\}', '', response)
    # Remove $ symbols if the string starts and ends with them
    response = re.sub(r'^\$|(?<!\\)\$', '', response)
    return response