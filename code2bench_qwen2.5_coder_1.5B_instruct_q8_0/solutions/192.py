from typing import Dict, Any

def _format_platform_constraints(platform: str, platform_adaptation: Dict[str, Any]) -> str:
    constraints = []
    
    # Extract content format rules and engagement patterns
    if 'content_format_rules' in platform_adaptation:
        content_format_rules = platform_adaptation['content_format_rules']
        if 'character_limit' in content_format_rules:
            constraints.append(f'- Character limit: {content_format_rules["character_limit"]}')
        if 'optimal_length' in content_format_rules:
            constraints.append(f'- Optimal length: {content_format_rules["optimal_length"]}')
    
    if 'engagement_patterns' in platform_adaptation:
        engagement_patterns = platform_adaptation['engagement_patterns']
        if 'posting_frequency' in engagement_patterns:
            constraints.append(f'- Posting frequency: {engagement_patterns["posting_frequency"]}')
    
    # Add platform-specific constraints
    if platform == 'twitter':
        constraints.append('- Twitter specific optimization')
    elif platform == 'linkedin':
        constraints.append('- LinkedIn specific optimization')
    elif platform == 'blog':
        constraints.append('- Blog specific optimization')
    else:
        constraints.append('- Standard platform optimization')
    
    return '- '.join(constraints) if constraints else '- Standard platform optimization'