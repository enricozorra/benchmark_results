from typing import Dict, List

def _parse_existing_framework_imports(content: str) -> Dict[str, List[str]]:
    framework_marker = "# SuperClaude Framework Components"
    if framework_marker not in content:
        return {}

    imports_dict = {}
    lines = content.split('\n')
    category = None
    for line in lines:
        line = line.strip()
        if line.startswith('# Category'):
            category = line.replace('# Category', '').strip()
            imports_dict[category] = []
        elif line.startswith('@import') and category is not None:
            import_name = line.replace('@import', '').strip()
            if import_name not in imports_dict[category]:
                imports_dict[category].append(import_name)

    return imports_dict