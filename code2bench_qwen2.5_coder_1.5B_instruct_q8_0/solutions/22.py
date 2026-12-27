import re

def fix_sqrt(string: str) -> str:
    # Regular expression to find all occurrences of \\sqrt followed by a non-space character
    pattern = r'\\sqrt([^ ]+)'
    
    # Function to add curly braces around the matched argument
    def replace(match):
        return f'\\sqrt{{{match.group(1)}}}'
    
    # Replace all occurrences in the string
    modified_string = re.sub(pattern, replace, string)
    
    return modified_string