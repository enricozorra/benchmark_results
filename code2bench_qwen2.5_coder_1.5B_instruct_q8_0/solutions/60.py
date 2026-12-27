from typing import List

def parse_topics_string(topics_string: str) -> List[str]:
    topics = set(topics_string.split(','))
    return list(topics)