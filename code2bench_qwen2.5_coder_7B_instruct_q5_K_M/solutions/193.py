from typing import Dict, List, Any

def _identify_content_gaps(content_type: Dict[str, Any], writing_style: Dict[str, Any]) -> List[str]:
    primary_type = content_type.get('primary_type', 'blog')
    tone = writing_style.get('tone', 'professional')

    suggestions = []

    if primary_type == 'blog':
        if tone == 'professional':
            suggestions.append('video')
        elif tone == 'casual':
            suggestions.append('podcast')
    elif primary_type == 'video':
        if tone == 'professional':
            suggestions.append('article')
        elif tone == 'casual':
            suggestions.append('infographic')

    return suggestions