from typing import List, Dict, Any

def collect_last_round_candidates(transcript: List[Dict[str, Any]], num_agents: int, last_round_index: int) -> List[Dict[str, Any]]:
    candidates = []
    for agent_id in range(1, num_agents + 1):
        record = transcript[last_round_index - 1]
        if 'answer' in record and record['answer']:
            text = record['answer']
        elif 'argument' in record and record['argument']:
            text = record['argument']
        else:
            continue
        candidates.append({'agent_id': agent_id, 'text': text})
    return candidates