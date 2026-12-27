from typing import Dict

def _compact_signals(signals_by_ticker: Dict[str, Dict]) -> Dict[str, Dict]:
    compacted_signals = {}
    for ticker, agents in signals_by_ticker.items():
        compacted_agents = {agent: agent_payload for agent, agent_payload in agents.items() if 'sig' in agent_payload and 'conf' in agent_payload}
        if compacted_agents:
            compacted_signals[ticker] = compacted_agents
    return compacted_signals