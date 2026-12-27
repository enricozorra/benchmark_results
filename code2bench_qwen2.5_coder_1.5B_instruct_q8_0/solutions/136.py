from typing import Any, List, Dict

def _reformat_messages(
    messages: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    reformatted_messages = []
    for message in messages:
        content_items = message.get("content", [])
        if all(item["type"] == "text" or not item.get("type") for item in content_items):
            # Convert multi-part text to a single string
            content = "\n".join([item["text"] for item in content_items])
            reformatted_messages.append({"role": message["role"], "content": content})
        else:
            # Keep the original message structure
            reformatted_messages.append(message)
    return reformatted_messages