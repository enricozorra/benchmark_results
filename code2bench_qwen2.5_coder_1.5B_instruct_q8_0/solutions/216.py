from typing import List

def _format_community_content(base_text: str, entities: List[str], keywords: List[str]) -> str:
    if not entities and not keywords:
        return base_text
    
    formatted_entities = ", ".join(entities[:3])
    remaining_entities_count = len(entities) - 3
    
    formatted_keywords = ", ".join(keywords[:3])
    remaining_keywords_count = len(keywords) - 3
    
    formatted_content = f"{base_text}\n  Contains:\n    Entities: {formatted_entities} and {remaining_entities_count} more\n    Keywords: {formatted_keywords} and {remaining_keywords_count} more"
    
    return formatted_content