import re

def _fix_sqrt(string: str) -> str:
    # Regular expression to find LaTeX square root expressions
    pattern = r'\\sqrt\{(.*?)\}'
    
    # Function to add curly braces around the argument of a square root
    def add_braces(match):
        return f'\\sqrt{{{match.group(1)}}}'
    
    # Replace all occurrences of the pattern with the modified version
    processed_string = re.sub(pattern, add_braces, string)
    
    return processed_string