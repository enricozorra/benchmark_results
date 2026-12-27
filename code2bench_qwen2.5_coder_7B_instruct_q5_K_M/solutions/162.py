from typing import Dict, Any

def parse_prompt_line(line: str) -> Dict[str, Any]:
    parts = line.split('--')
    parsed_dict = {'prompt': parts[0].strip()}
    
    for part in parts[1:]:
        key_value = part.strip().split()
        if len(key_value) == 2:
            key, value = key_value
            if key.startswith('w'):
                parsed_dict['image_size_width'] = int(value)
            elif key.startswith('h'):
                parsed_dict['image_size_height'] = int(value)
            elif key.startswith('d'):
                parsed_dict['seed'] = int(value)
            elif key.startswith('s'):
                parsed_dict['infer_steps'] = int(value)
            elif key.startswith('fs'):
                parsed_dict['flow_shift'] = float(value)
            elif key.startswith('i'):
                parsed_dict['image_path'] = value
            elif key.startswith('ci'):
                parsed_dict['control_image_path'] = value
    
    return parsed_dict