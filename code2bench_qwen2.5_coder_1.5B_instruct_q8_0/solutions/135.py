def fullwidth_to_halfwidth(s: str) -> str:
    result = ""
    for char in s:
        if '\u3000' <= char <= '\u9fa5':  # Full-width space to half-width space
            result += ' '
        elif '\uff01' <= char <= '\uff5E':  # Full-width characters to half-width equivalents
            result += chr(ord(char) - 0xFEE0)
        else:
            result += char
    return result