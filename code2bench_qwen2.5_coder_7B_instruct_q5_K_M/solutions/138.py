from typing import Dict

def _compact_signals(signals_by_ticker: Dict[str, Dict]) -> Dict[str, Dict]:
    compacted = {}
    for ticker, agents in signals_by_ticker.items():
        valid_agents = {}
        for agent_id, payload in agents.items():
            if 'sig' in payload or 'signal' in payload and 'conf' in payload or 'confidence' in payload:
                valid_payload = {'sig': payload.get('sig', payload.get('signal')), 'conf': payload.get('conf', payload.get('confidence'))}
                valid_agents[agent_id] = valid_payload
        if valid_agents:
            compacted[ticker] = valid_agents
    return compacted