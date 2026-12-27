from typing import List

def parse_topics_string(topics_string: str) -> List[str]:
    if not topics_string.strip():
        return []
    
    topics = topics_string.split(',')
    unique_topics = []
    seen = set()
    
    for topic in topics:
        cleaned_topic = topic.strip()
        if cleaned_topic and cleaned_topic not in seen:
            unique_topics.append(cleaned_topic)
            seen.add(cleaned_topic)
    
    return unique_topics