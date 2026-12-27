from typing import Dict

def calculate_best_pass_at_1(query_results: Dict[str, Dict[str, str]]) -> float:
    round_correct = {"round1": 0, "round2": 0, "round3": 0}
    
    for query in query_results.values():
        for round_name, result in query.items():
            if result == "Correct":
                round_correct[round_name] += 1
    
    total_queries = len(query_results)
    pass_rates = {
        "round1": round(round_correct["round1"] / total_queries * 100, 2),
        "round2": round(round_correct["round2"] / total_queries * 100, 2),
        "round3": round(round_correct["round3"] / total_queries * 100, 2)
    }
    
    return max(pass_rates.values())