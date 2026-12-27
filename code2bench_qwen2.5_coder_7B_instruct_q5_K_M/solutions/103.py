import re

def _optimize_prompt_for_imagen(prompt: str) -> str:
    # Remove Gemini-specific formatting
    prompt = re.sub(r'Enhanced prompt:', '', prompt)
    prompt = re.sub(r'Aspect ratio:', '', prompt)

    # Clean up extra whitespace by joining the prompt into a single line
    prompt = ' '.join(prompt.split())

    # Add specific enhancements if the prompt contains keywords related to LinkedIn professional content or technology
    if any(keyword in prompt.lower() for keyword in ['linkedin', 'professional', 'content', 'technology']):
        prompt += " - Enhance your LinkedIn profile with engaging and informative content."

    # Ensure the prompt does not exceed Imagen's 480 token limit by truncating it if necessary
    max_tokens = 480
    if len(prompt) > max_tokens:
        prompt = prompt[:max_tokens]

    return prompt