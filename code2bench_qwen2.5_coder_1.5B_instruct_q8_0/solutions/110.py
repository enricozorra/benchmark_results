from typing import Dict, List, Any

def get_termination_value(item: Dict[str, Any]) -> str:
    if 'termination' in item:
        return item['termination']
    
    messages = item.get('messages', [])
    if not messages:
        return 'unknown'
    
    last_message = messages[-1]
    if 'content' in last_message and '<answer>' in last_message['content'] and '</answer>' in last_message['content']:
        return 'answered'
    
    if 'max_turns_reached' in last_message['content']:
        return 'max_turns_reached'
    
    if 'max_tokens_reached' in last_message['content']:
        return 'max_tokens_reached'
    
    return 'unknown'