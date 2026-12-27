def remove_consecutive_t(input_str: str) -> str:
    result = []
    i = 0
    while i < len(input_str):
        if input_str[i] == 't':
            count = 1
            while i + 1 < len(input_str) and input_str[i + 1] == 't':
                count += 1
                i += 1
            if count >= 3:
                result.append('t' * (count - 2))
            else:
                result.append('t')
        else:
            result.append(input_str[i])
        i += 1
    return ''.join(result)