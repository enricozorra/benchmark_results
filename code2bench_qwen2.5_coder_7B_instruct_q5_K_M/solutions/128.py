from typing import List, Dict, Any

def format_transcript(transcript: List[Dict[str, Any]]) -> str:
    if not transcript:
        return "(empty)"
    
    formatted_transcript = []
    for turn in transcript:
        round_num = turn['round']
        agent_id = turn['agent_id']
        role = turn['role']
        argument = turn.get('argument', '')
        answer = turn.get('answer', '')
        
        if argument and answer:
            formatted_turn = f"[Round {round_num}] Agent#{agent_id} ({role})\nArgument: {argument}\nAnswer: {answer}\n"
        elif argument:
            formatted_turn = f"[Round {round_num}] Agent#{agent_id} ({role})\nArgument: {argument}\n"
        else:
            formatted_turn = f"[Round {round_num}] Agent#{agent_id} ({role})\nArgument: \nAnswer: {answer}\n"
        
        formatted_transcript.append(formatted_turn)
    
    return ''.join(formatted_transcript)