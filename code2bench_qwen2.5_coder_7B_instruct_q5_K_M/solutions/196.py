import re

def _heuristic_transition(previous_text: str, current_heading: str) -> str:
    previous_text = previous_text[-240:]  # Ensure only the last 240 characters are considered
    
    keywords_challenges = ["problem", "issue", "challenge"]
    keywords_approach = ["solution", "approach", "method"]
    keywords_important = ["important", "crucial", "essential"]
    
    if any(keyword in previous_text.lower() for keyword in keywords_challenges):
        return f"In light of the challenges discussed, let's explore potential solutions."
    elif any(keyword in previous_text.lower() for keyword in keywords_approach):
        return f"Building on our approach, we will now delve into the next step."
    elif any(keyword in previous_text.lower() for keyword in keywords_important):
        return f"As we move forward, it is crucial to focus on {current_heading}."
    else:
        return f"Now that we have covered the basics, let's explore {current_heading} in more detail."