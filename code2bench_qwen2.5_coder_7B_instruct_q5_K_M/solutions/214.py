from typing import Dict, List

def organize_imports_by_category(files_by_category: Dict[str, List[str]]) -> str:
    if not files_by_category:
        return ""

    result = ["SuperClaude Framework Components"]
    
    for category, files in sorted(files_by_category.items()):
        result.append(f"\n{category}:")
        for file_name in sorted(files):
            result.append(f"@{file_name}")

    return "\n".join(result)