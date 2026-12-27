from typing import Dict, Any

def _format_product_context_md(data: Dict[str, Any]) -> str:
    markdown = "# Product Context\n"
    
    for key, value in data.items():
        heading = f"## {key.replace('_', ' ').title()}"
        markdown += f"{heading}\n"
        
        if isinstance(value, str):
            markdown += value + "\n"
        elif isinstance(value, list):
            markdown += "*   " + "\n*   ".join(map(str, value)) + "\n"
        else:
            markdown += str(value) + "\n"
    
    return markdown