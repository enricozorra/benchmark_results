from typing import Dict, Union

def build_expected_version_hex(matches: Dict[str, Union[int, str]]) -> str:
    major = matches['MAJOR']
    minor = matches['MINOR']
    patch = matches['PATCH']

    if not isinstance(major, int) or not isinstance(minor, int):
        raise RuntimeError("Major and minor version components must be integers.")

    patch_level = '0'
    serial = '0'

    if '.' in patch:
        patch_level, serial_part = patch.split('.')
        if len(serial_part) != 2:
            raise RuntimeError("Patch level identifier and serial number must be provided.")
        patch_level = patch_level.upper()
        if not patch_level.isalpha():
            raise RuntimeError("Patch level identifier must be a single alphabetic character.")
        serial = serial_part[0]
        if not serial.isdigit() or int(serial) > 15:
            raise RuntimeError("Serial number must be a single digit between 0 and 15.")

    hex_version = f'0x{major:02X}{minor:02X}{int(patch):02X}{patch_level}{serial}'
    return hex_version