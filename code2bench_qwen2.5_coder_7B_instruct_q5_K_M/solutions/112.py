from typing import Dict

def calculate_avg_pass_at_3(query_results: Dict[str, Dict[str, str]]) -> float:
    total_correct = 0
    total_queries = len(query_results)
    
    for query in query_results.values():
        round1 = query['round1'] == 'Correct'
        round2 = query['round2'] == 'Correct'
        round3 = query['round3'] == 'Correct'
        
        total_correct += round1 + round2 + round3
    
    avg_pass_rate = (total_correct / (total_queries * 3)) * 100
    return round(avg_pass_rate, 2)