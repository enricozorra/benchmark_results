from typing import Dict, Any, List

def _build_command_line_options(test_options: Dict[str, Any]) -> List[str]:
    command_line_args = []
    for key, value in test_options.items():
        if isinstance(value, bool):
            if value:
                command_line_args.append(f"--{key}")
            else:
                command_line_args.append(f"--no-{key}")
        elif isinstance(value, list):
            for item in value:
                command_line_args.append(f"--{key} {item}")
        else:
            command_line_args.append(f"--{key} {value}")
    return command_line_args