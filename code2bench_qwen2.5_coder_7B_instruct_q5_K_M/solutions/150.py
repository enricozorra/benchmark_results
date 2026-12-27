def format_mins_timer(mins: float) -> str:
    if mins == 0:
        return '0 min'
    
    seconds = mins * 60
    hours = seconds / 3600
    days = hours / 24
    
    if minutes < 60:
        return f'{mins:.0f} min' if mins.is_integer() else f'{mins:.2f} min'
    elif hours < 24:
        return f'{hours:.0f} hrs' if hours.is_integer() else f'{hours:.2f} hrs'
    else:
        return f'{days:.2f} days'