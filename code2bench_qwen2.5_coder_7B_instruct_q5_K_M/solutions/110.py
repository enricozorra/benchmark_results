from typing import Dict, List, Any

def get_termination_value(item: Dict[str, Any]) -> str:
    if 'termination' in item:
        return item['termination']
    
    if 'messages' not in item or not item['messages']:
        return 'unknown'
    
    last_message = item['messages'][-1]
    content = last_message.get('content', '')
    
    if 'max_turns_reached' in content:
        return 'max_turns_reached'
    elif 'max_tokens_reached' in content:
        return 'max_tokens_reached'
    elif '<answer>' in content and '</answer>' in content:
        return 'answered'
    
    return 'unknown'