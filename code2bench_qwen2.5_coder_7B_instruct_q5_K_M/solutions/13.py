from typing import Dict, Any

def _format_product_context_md(data: Dict[str, Any]) -> str:
    markdown = "# Product Context\n"
    for key, value in data.items():
        formatted_key = key.replace('_', ' ').title()
        markdown += f"## {formatted_key}\n"
        if isinstance(value, list):
            markdown += "\n".join(f"*   {item}" for item in value) + "\n"
        else:
            markdown += str(value) + "\n\n"
    return markdown