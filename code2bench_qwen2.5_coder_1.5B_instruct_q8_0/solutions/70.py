from typing import List, Dict, Any, Union

def extract_content_string(content: Union[str, List[Union[str, Dict[str, Any]]], Any]) -> str:
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        result = []
        for item in content:
            if isinstance(item, dict) and 'type' in item and 'text' in item:
                result.append(item['text'])
            elif isinstance(item, dict) and 'type' in item and 'name' in item:
                result.append(f'[Tool: {item["name"]}]')
        return ' '.join(result)
    else:
        return str(content)