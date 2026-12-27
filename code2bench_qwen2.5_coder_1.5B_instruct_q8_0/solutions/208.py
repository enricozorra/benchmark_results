from typing import List, Dict

def _validate_messages(messages: List[Dict[str, str]]) -> bool:
    if not messages or len(messages) < 1:
        return False
    
    first_message = messages[0]
    
    if 'role' not in first_message or first_message['role'] not in ['system', 'user', 'assistant']:
        return False
    
    for message in messages[1:]:
        if 'role' not in message or message['role'] not in ['system', 'user', 'assistant']:
            return False
        if 'content' not in message:
            return False
    
    return True