def remove_mnemonic_marker(label: str) -> str:
    result = []
    skip_next = False
    for char in label:
        if skip_next:
            skip_next = False
            continue
        if char == '&':
            skip_next = True
        else:
            result.append(char)
    return ''.join(result)