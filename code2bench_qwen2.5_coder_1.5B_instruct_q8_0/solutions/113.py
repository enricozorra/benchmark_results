from typing import Dict, Optional

def extract_duration_from_data(movie_data: Dict[str, Any]) -> Optional[int]:
    if 'duration_secs' in movie_data:
        return movie_data['duration_secs']
    
    duration = movie_data.get('duration')
    if isinstance(duration, (int, float)):
        return int(duration * 60)
    
    if isinstance(duration, str):
        if ':' in duration:
            hours, minutes, seconds = map(int, duration.split(':'))
            return hours * 3600 + minutes * 60 + seconds
        else:
            minutes, seconds = map(int, duration.split(':'))
            return minutes * 60 + seconds
    
    return None