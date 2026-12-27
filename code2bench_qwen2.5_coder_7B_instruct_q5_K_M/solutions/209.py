import re

def _clean_content(content: str) -> str:
    # Remove trailing whitespace from each line
    content = '\n'.join(line.rstrip() for line in content.splitlines())
    
    # Remove empty lines from the beginning and end of the content
    content = re.sub(r'^\s*\n|\n\s*$', '', content, flags=re.MULTILINE)
    
    return content