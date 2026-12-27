import re

def extract_boxed_answer(text: str) -> str | None:
    # Regular expression to find the last occurrence of a LaTeX-like 'boxed{...}' pattern
    pattern = r'boxed{(.*?)}'
    
    # Find all matches in the text
    matches = re.findall(pattern, text)
    
    if matches:
        # Return the content of the last match
        return matches[-1]
    else:
        # Return None if no match is found
        return None