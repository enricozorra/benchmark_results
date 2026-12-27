from typing import List

def _format_community_content(base_text: str, entities: List[str], keywords: List[str]) -> str:
    formatted_entities = []
    if entities:
        if len(entities) > 3:
            formatted_entities.append(", ".join(entities[:3]))
            formatted_entities.append(f"and {len(entities) - 3} more")
        else:
            formatted_entities.extend(entities)
    
    formatted_keywords = []
    if keywords:
        if len(keywords) > 3:
            formatted_keywords.append(", ".join(keywords[:3]))
            formatted_keywords.append(f"and {len(keywords) - 3} more")
        else:
            formatted_keywords.extend(keywords)
    
    contains_text = ""
    if formatted_entities or formatted_keywords:
        contains_text += "  Contains:\n"
        if formatted_entities:
            contains_text += f"    Entities: {', '.join(formatted_entities)}\n"
        if formatted_keywords:
            contains_text += f"    Keywords: {', '.join(formatted_keywords)}\n"
    
    return base_text + contains_text