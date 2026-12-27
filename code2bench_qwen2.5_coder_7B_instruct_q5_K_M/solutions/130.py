from typing import List, Dict, Any

def collect_round_candidates(transcript: List[Dict[str, Any]], num_agents: int, round_index: int) -> List[Dict[str, str]]:
    candidates = []
    for agent_id in range(1, num_agents + 1):
        for record in transcript:
            if record['agent_id'] == agent_id and record['round'] == round_index:
                text = record.get('answer', '') or record.get('argument', '')
                if text:
                    candidates.append({'agent_id': agent_id, 'text': text})
                    break
    return candidates