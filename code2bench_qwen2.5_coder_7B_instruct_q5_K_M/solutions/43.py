import re

def to_data_url(image_str: str) -> str:
    if not isinstance(image_str, str):
        return image_str
    
    data_url_pattern = r'^data:image/[^;]+;base64,[^"]+$'
    http_https_url_pattern = r'^(http|https)://[^\s]+$'
    
    if re.match(data_url_pattern, image_str) or re.match(http_https_url_pattern, image_str):
        return image_str
    
    base64_pattern = r'^[A-Za-z0-9+/]+={0,2}$'
    if re.match(base64_pattern, image_str):
        return f'data:image/png;base64,{image_str}'
    
    return image_str