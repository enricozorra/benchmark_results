from typing import Optional

def compare_numerical_ans(ans_p: Optional[str], ans_l: str) -> bool:
    if ans_p is None:
        return False
    
    # Normalize the answers by removing commas, dollar signs, and converting percentages to decimals
    def normalize_answer(answer):
        if isinstance(answer, str):
            answer = answer.replace(',', '').replace('$', '')
            if '%' in answer:
                answer = float(answer[:-1]) / 100
        return float(answer)
    
    ans_p_normalized = normalize_answer(ans_p)
    ans_l_normalized = normalize_answer(ans_l)
    
    # Compare the normalized numerical values within a small tolerance
    return abs(ans_p_normalized - ans_l_normalized) < 1e-3