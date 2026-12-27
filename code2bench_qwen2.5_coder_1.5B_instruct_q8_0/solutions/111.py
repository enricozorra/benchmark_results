from typing import Dict

def calculate_best_pass_at_1(query_results: Dict[str, Dict[str, str]]) -> float:
    round_correct = {round_name: 0 for round_name in ["round1", "round2", "round3"]}
    
    for query_id, results in query_results.items():
        for round_name, result in results.items():
            if result == "Correct":
                round_correct[round_name] += 1
    
    highest_pass_rate = max(round_correct.values()) / len(query_results) * 100
    return round(highest_pass_rate, 2)