import re

def remove_binary_diffs(patch_text: str) -> str:
    cleaned_patch = []
    current_block = []

    for line in patch_text.split('\n'):
        if line.startswith('diff --git'):
            if current_block and 'Binary files' not in current_block[0]:
                cleaned_patch.append('\n'.join(current_block))
            current_block = [line]
        else:
            current_block.append(line)

    # Add the last block if it's not binary
    if current_block and 'Binary files' not in current_block[0]:
        cleaned_patch.append('\n'.join(current_block))

    return '\n'.join(cleaned_patch)