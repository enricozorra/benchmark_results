from typing import Dict, Any, Optional

def extract_duration_from_data(movie_data: Dict[str, Any]) -> Optional[int]:
    if 'duration_secs' in movie_data:
        return int(movie_data['duration_secs'])
    
    duration_str = movie_data.get('duration')
    if duration_str is None:
        return None
    
    try:
        if ':' in duration_str:
            parts = duration_str.split(':')
            if len(parts) == 2:  # MM:SS format
                minutes, seconds = map(int, parts)
                return minutes * 60 + seconds
            elif len(parts) == 3:  # HH:MM:SS format
                hours, minutes, seconds = map(int, parts)
                return hours * 3600 + minutes * 60 + seconds
        else:
            minutes = int(duration_str)
            return minutes * 60
    except ValueError:
        return None