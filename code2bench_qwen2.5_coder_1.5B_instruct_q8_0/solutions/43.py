import base64

def to_data_url(image_str: str) -> str:
    if image_str.startswith('data:') or image_str.startswith('http://') or image_str.startswith('https://'):
        return image_str
    elif image_str.startswith('base64,'):
        try:
            decoded_image = base64.b64decode(image_str[7:])
            return f'data:image/png;base64,{decoded_image.decode()}'
        except Exception as e:
            print(f"Error decoding base64 string: {e}")
            return image_str
    elif not isinstance(image_str, str) or len(image_str) == 0:
        return image_str