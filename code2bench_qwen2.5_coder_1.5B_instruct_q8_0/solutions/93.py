def remove_mnemonic_marker(label: str) -> str:
    result = []
    for i in range(len(label)):
        if label[i] == '&':
            if i + 1 < len(label) and label[i + 1] != '&':
                result.append(label[i])
        else:
            result.append(label[i])
    return ''.join(result)