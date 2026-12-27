from typing import List, Dict, Any

def collect_last_round_candidates(transcript: List[Dict[str, Any]], num_agents: int, last_round_index: int) -> List[Dict[str, Any]]:
    candidates = []
    for agent_id in range(1, num_agents + 1):
        last_record = None
        for record in transcript:
            if record['agent_id'] == agent_id and record['round'] == last_round_index:
                last_record = record
        if last_record:
            response_text = last_record.get('answer', '') or last_record.get('argument', '')
            if response_text:
                candidates.append({'agent_id': agent_id, 'text': response_text})
    return candidates