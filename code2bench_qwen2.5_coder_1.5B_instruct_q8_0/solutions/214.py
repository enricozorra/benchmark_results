from typing import Dict, List

def organize_imports_by_category(files_by_category: Dict[str, List[str]]) -> str:
    if not files_by_category:
        return ""

    header = "SuperClaude Framework Components\n"
    sections = []

    for category, files in sorted(files_by_category.items()):
        if files:
            section_header = f"@{category}\n"
            sorted_files = sorted(files)
            section_content = "\n".join(f"@{file}" for file in sorted_files)
            section = section_header + section_content
            sections.append(section)

    return header + "\n\n".join(sections)