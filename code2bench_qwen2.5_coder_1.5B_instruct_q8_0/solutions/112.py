from typing import Dict

def calculate_avg_pass_at_3(query_results: Dict[str, Dict[str, str]]) -> float:
    total_correct = 0
    total_rounds = 0
    
    for query in query_results.values():
        correct_count = sum(1 for result in query.values() if result == 'Correct')
        total_correct += correct_count
        total_rounds += len(query)
    
    avg_pass_at_3 = (total_correct / total_rounds) * 100
    return round(avg_pass_at_3, 2)