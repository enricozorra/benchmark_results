from typing import List, Dict

def format_chat_prompt(messages: List[Dict[str, str]]) -> str:
    prompt = ""
    for message in messages:
        if message['role'] == 'user':
            prompt += f"stuser\n{message['content']}]]></s>\n"
        elif message['role'] == 'assistant':
            prompt += f"stassistant\n{message['content']}]]></s>\n"
    prompt += "stassistant\n"
    return prompt