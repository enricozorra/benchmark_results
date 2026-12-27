from typing import Dict

def _rule_based_analysis(previous_text: str, current_text: str) -> Dict[str, float]:
    flow_score = 0.0
    progression_score = 0.0
    consistency_score = 0.0

    if previous_text.endswith(('.', '!', '?')):
        flow_score += 0.1

    if "therefore" in current_text or "next" in current_text:
        progression_score += 0.2

    if len(current_text.split()) > 120:
        consistency_score += 0.1

    if "however" in current_text or "but" in current_text:
        flow_score += 0.1

    # Cap scores at 1.0
    flow_score = min(flow_score, 1.0)
    progression_score = min(progression_score, 1.0)
    consistency_score = min(consistency_score, 1.0)

    return {
        "flow": flow_score,
        "progression": progression_score,
        "consistency": consistency_score
    }