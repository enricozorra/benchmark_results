import re

def extract_boxed_content(ans: str) -> str:
    # Regular expression to find the last occurrence of \boxed{...}
    pattern = r'\\boxed{(.*?)}'
    
    # Search for the pattern in the input string
    match = re.search(pattern, ans)
    
    if match:
        # Return the content within the matched group
        return match.group(1)
    else:
        # Return the original string if no \boxed{} command is found
        return ans