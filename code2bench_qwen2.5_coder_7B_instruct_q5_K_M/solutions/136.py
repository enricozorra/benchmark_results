from typing import Any, List, Dict

def _reformat_messages(
    messages: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    reformatted_messages = []
    for message in messages:
        content = message.get("content")
        if isinstance(content, list):
            plain_text_parts = [item["text"] for item in content if "type" not in item or item["type"] == "text"]
            if all(plain_text_parts):
                message["content"] = "\n".join(plain_text_parts)
        reformatted_messages.append(message)
    return reformatted_messages