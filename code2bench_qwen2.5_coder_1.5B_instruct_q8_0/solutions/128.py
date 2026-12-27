from typing import List, Dict, Any

def format_transcript(transcript: List[Dict[str, Any]]) -> str:
    if not transcript:
        return "(empty)"
    
    formatted = []
    for turn in transcript:
        agent_id = turn['agent_id']
        round_num = turn['round']
        role = turn['role']
        argument = turn.get('argument', '')
        answer = turn.get('answer', '')
        
        if argument and answer:
            formatted.append(f"[Round {round_num}] Agent#{agent_id} ({role})\nArgument: {argument}\nAnswer: {answer}\n")
        elif argument:
            formatted.append(f"[Round {round_num}] Agent#{agent_id} ({role})\nArgument: {argument}\n")
        else:
            formatted.append(f"[Round {round_num}] Agent#{agent_id} ({role})\nArgument: \nAnswer: {answer}\n")
    
    return '\n'.join(formatted)