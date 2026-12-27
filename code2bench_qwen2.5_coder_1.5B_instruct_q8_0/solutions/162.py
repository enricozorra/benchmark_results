from typing import Dict, Any

def parse_prompt_line(line: str) -> Dict[str, Any]:
    prompt = line.split(' --')[0]
    overrides = {}
    for arg in line.split(' --')[1:]:
        key, value = arg.split('=')
        if key == 'w':
            overrides['image_size_width'] = int(value)
        elif key == 'h':
            overrides['image_size_height'] = int(value)
        elif key == 'd':
            overrides['seed'] = int(value)
        elif key == 's':
            overrides['infer_steps'] = int(value)
        elif key == 'fs':
            overrides['flow_shift'] = float(value)
        elif key == 'i':
            overrides['image_path'] = value
        elif key == 'c':
            overrides['control_image_path'] = value
    return {'prompt': prompt, **overrides}