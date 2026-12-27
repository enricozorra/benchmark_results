from typing import List, Dict

def _validate_messages(messages: List[Dict[str, str]]) -> bool:
    if not messages or messages[0]['role'] != 'system':
        return False
    
    valid_roles = {'system', 'user', 'assistant'}
    
    for message in messages:
        if not isinstance(message, dict) or 'role' not in message or 'content' not in message:
            return False
        if message['role'] not in valid_roles or not isinstance(message['content'], str):
            return False
    
    return True