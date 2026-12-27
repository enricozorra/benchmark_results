from typing import *
from urllib.parse import urlparse, urlunparse

def convert_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.path.endswith('/mcp') or parsed.path.endswith('/mcp/'):
        return url
    elif parsed.path.endswith('/sse'):
        return url.replace('/sse', '/mcp/')
    else:
        return urlunparse((parsed.scheme, parsed.netloc, parsed.path + '/mcp/', parsed.params, parsed.query, parsed.fragment))