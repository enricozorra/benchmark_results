from typing import Dict, Any

def _format_platform_constraints(platform: str, platform_adaptation: Dict[str, Any]) -> str:
    constraints = []

    content_format_rules = platform_adaptation.get('content_format_rules', {})
    engagement_patterns = platform_adaptation.get('engagement_patterns', {})

    if 'character_limit' in content_format_rules:
        constraints.append(f"- Character limit: {content_format_rules['character_limit']}")
    if 'optimal_length' in content_format_rules:
        constraints.append(f"- Optimal length: {content_format_rules['optimal_length']}")

    if 'posting_frequency' in engagement_patterns:
        constraints.append(f"- Posting frequency: {engagement_patterns['posting_frequency']}")

    platform_specific_constraints = {
        'twitter': "- Use Twitter-specific hashtags",
        'linkedin': "- Share articles and insights",
        'blog': "- Publish detailed blog posts"
    }

    if platform in platform_specific_constraints:
        constraints.append(platform_specific_constraints[platform])

    return '\n'.join(constraints) or '- Standard platform optimization'