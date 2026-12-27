import re

def normalize_base_url(url: str) -> str:
    if not url:
        return url
    
    # Check if the URL has a protocol
    if not re.match(r'https?://', url):
        # Determine the protocol based on the domain
        if re.match(r'localhost|127\.0\.0\.1|\[::1\]', url):
            url = 'http://' + url
        else:
            url = 'https://' + url
    
    # Ensure the URL ends with a trailing slash
    if not url.endswith('/'):
        url += '/'
    
    return url