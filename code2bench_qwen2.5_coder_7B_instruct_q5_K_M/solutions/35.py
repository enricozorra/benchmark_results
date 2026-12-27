from typing import Optional

def compare_numerical_ans(ans_p: Optional[str], ans_l: str) -> bool:
    if ans_p is None:
        return False
    
    def normalize_answer(ans: str) -> float:
        ans = ans.replace(',', '').replace('$', '')
        if '%' in ans:
            ans = float(ans.rstrip('%')) / 100
        return float(ans)
    
    try:
        normalized_ans_p = normalize_answer(ans_p)
        normalized_ans_l = normalize_answer(ans_l)
        return abs(normalized_ans_p - normalized_ans_l) < 1e-3
    except ValueError:
        return False