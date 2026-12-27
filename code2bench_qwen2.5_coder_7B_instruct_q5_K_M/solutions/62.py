from typing import List, Dict, Any

def get_messages_summary(messages: List[Dict[str, Any]]) -> Dict[str, Any]:
    summary = {
        'total': 0,
        'by_type': {},
        'by_model': {},
        'total_tokens': 0
    }

    for message in messages:
        summary['total'] += 1
        message_type = message.get('type')
        model = message.get('model')
        tokens = message.get('tokens', {'input': 0, 'output': 0})

        if message_type in summary['by_type']:
            summary['by_type'][message_type] += 1
        else:
            summary['by_type'][message_type] = 1

        if model in summary['by_model']:
            summary['by_model'][model] += 1
        else:
            summary['by_model'][model] = 1

        summary['total_tokens'] += tokens['input'] + tokens['output']

    return summary