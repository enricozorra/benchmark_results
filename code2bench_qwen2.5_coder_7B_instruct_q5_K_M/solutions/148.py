from datetime import datetime

def time_to_24hrtime(hhmmss: str) -> str:
    if ':' not in hhmmss or hhmmss[-1].lower() not in ['a', 'p']:
        return hhmmss
    
    try:
        dt = datetime.strptime(hhmmss, '%I:%M:%S%p')
        return dt.strftime('%H:%M:%S')
    except ValueError:
        return hhmmss