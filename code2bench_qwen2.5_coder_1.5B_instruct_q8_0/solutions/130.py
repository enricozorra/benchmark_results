from typing import List, Dict, Any

def collect_round_candidates(transcript: List[Dict[str, Any]], num_agents: int, round_index: int) -> List[Dict[str, str]]:
    candidates = []
    for agent_id in range(1, num_agents + 1):
        record = next((record for record in transcript if record['agent_id'] == agent_id and record['round'] == round_index), None)
        if record:
            answer = record.get('answer', '')
            argument = record.get('argument', '')
            text = answer if answer else argument
            candidates.append({'agent_id': agent_id, 'text': text})
    return candidates