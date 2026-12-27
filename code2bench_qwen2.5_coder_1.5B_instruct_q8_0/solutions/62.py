from typing import List, Dict, Any

def get_messages_summary(messages: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not messages:
        return {'total': 0, 'by_type': {}, 'by_model': {}, 'total_tokens': 0}

    total = len(messages)
    by_type = {msg['type']: msg['type'] for msg in messages}
    by_model = {msg['model']: msg['model'] for msg in messages}
    total_tokens = sum(msg['tokens']['input'] + msg['tokens']['output'] for msg in messages)

    return {'total': total, 'by_type': by_type, 'by_model': by_model, 'total_tokens': total_tokens}