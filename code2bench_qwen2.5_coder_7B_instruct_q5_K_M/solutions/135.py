import string

def fullwidth_to_halfwidth(s: str) -> str:
    halfwidth_map = {chr(i): chr(i - 0xFEE0) for i in range(0xFF01, 0xFF5F)}
    halfwidth_map.update({chr(0x3000): ' '})
    
    return ''.join(halfwidth_map.get(c, c) for c in s)