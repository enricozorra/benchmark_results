from typing import Dict

def _rule_based_analysis(previous_text: str, current_text: str) -> Dict[str, float]:
    flow_score = 0.0
    consistency_score = 0.0
    progression_score = 0.0

    # Check for sentence-ending punctuation in previous text
    if previous_text.endswith(('.', '!', '?')):
        flow_score += 0.1

    # Check for progression keywords in current text
    progression_keywords = ["therefore", "next"]
    for keyword in progression_keywords:
        if keyword in current_text.lower():
            progression_score += 0.2

    # Check for length of current text
    words_in_current_text = len(current_text.split())
    if words_in_current_text > 120:
        consistency_score += 0.1

    # Check for flow keywords in current text
    flow_keywords = ["however", "but"]
    for keyword in flow_keywords:
        if keyword in current_text.lower():
            flow_score += 0.1

    # Cap scores at 1.0
    flow_score = min(flow_score, 1.0)
    consistency_score = min(consistency_score, 1.0)
    progression_score = min(progression_score, 1.0)

    return {
        "flow": flow_score,
        "consistency": consistency_score,
        "progression": progression_score
    }