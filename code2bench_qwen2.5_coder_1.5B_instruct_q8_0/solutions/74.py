from typing import *
from urllib.parse import urlparse, urlunparse

def normalize_base_url(url: str) -> str:
    if not url:
        return url
    
    parsed = urlparse(url)
    
    # Ensure protocol is 'http://' or 'https://'
    if not parsed.scheme:
        if parsed.hostname.startswith('localhost'):
            parsed.scheme = 'http'
        else:
            parsed.scheme = 'https'
    
    # Ensure trailing slash
    if not parsed.path.endswith('/'):
        parsed.path += '/'
    
    return urlunparse(parsed)