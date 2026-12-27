from typing import Dict, List

def _parse_existing_framework_imports(content: str) -> Dict[str, List[str]]:
    framework_marker = "# SuperClaude Framework Components"
    if framework_marker not in content:
        return {}

    categories = {}
    current_category = None
    lines = content.split('\n')

    for line in lines:
        if line.strip().startswith(framework_marker):
            current_category = line.strip()[len(framework_marker):].strip()
            categories[current_category] = []
        elif current_category and not line.strip().startswith('#'):
            categories[current_category].append(line.strip())

    return categories