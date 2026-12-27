from typing import Dict, List, Any

def _identify_content_gaps(content_type: Dict[str, Any], writing_style: Dict[str, Any]) -> List[str]:
    primary_type = content_type.get('primary_type', 'blog')
    tone = writing_style.get('tone', 'professional')

    if primary_type == 'blog':
        if tone == 'casual':
            return ['video']
        else:
            return ['article', 'podcast']
    elif primary_type == 'video':
        if tone == 'casual':
            return ['blog']
        else:
            return ['podcast', 'live-stream']

# Example usage
content_type = {'primary_type': 'blog'}
writing_style = {'tone': 'professional'}
print(_identify_content_gaps(content_type, writing_style))  # Output: ['article', 'podcast']