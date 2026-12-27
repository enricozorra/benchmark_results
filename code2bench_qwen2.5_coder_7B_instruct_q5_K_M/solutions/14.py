def convert_url(url: str) -> str:
    if url.endswith('/mcp') or url.endswith('/mcp/'):
        return url + '/'
    elif url.endswith('/sse'):
        return url.replace('/sse', '/mcp/')
    else:
        return url + '/mcp/'