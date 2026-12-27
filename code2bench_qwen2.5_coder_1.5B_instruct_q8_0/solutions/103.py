from typing import *
from collections import *

def _optimize_prompt_for_imagen(prompt: str) -> str:
    # Remove Gemini-specific formatting
    prompt = re.sub(r'Enhanced prompt:', '', prompt)
    prompt = re.sub(r'Aspect ratio:', '', prompt)

    # Clean up extra whitespace
    prompt = ' '.join(prompt.split())

    # Add specific enhancements if the prompt contains keywords related to LinkedIn professional content or technology
    if 'LinkedIn' in prompt or 'technology' in prompt:
        prompt += ' for LinkedIn'

    # Ensure the prompt does not exceed Imagen's 480 token limit by truncating it if necessary
    if len(prompt) > 480:
        prompt = prompt[:480]

    return prompt