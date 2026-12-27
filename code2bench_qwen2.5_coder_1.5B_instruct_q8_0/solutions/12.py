from typing import Dict, Union

def build_expected_version_hex(matches: Dict[str, Union[int, str]]) -> str:
    major = matches['MAJOR']
    minor = matches['MINOR']
    patch_level = matches['PATCH']

    if not isinstance(patch_level, str) or len(patch_level) > 2 or not patch_level[0].isalpha() or not patch_level[1:].isdigit():
        raise RuntimeError("Invalid 'PATCH' component")

    level_identifier = patch_level[0]
    serial_number = int(patch_level[1:])

    return f"0x{major:02X}{minor:02X}{serial_number:02X}{level_identifier}"