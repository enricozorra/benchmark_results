import re

def remove_binary_diffs(patch_text: str) -> str:
    diff_blocks = re.split(r'diff --git a/.* b/.*\n', patch_text)
    cleaned_blocks = []
    
    for block in diff_blocks:
        if 'Binary files' not in block:
            cleaned_blocks.append('diff --git a/.* b/.*\n' + block)
    
    return ''.join(cleaned_blocks)