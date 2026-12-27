from typing import List

def _generate_episode_range_string(episode_indices: List[int]) -> str:
    if not episode_indices:
        return "无"
    
    episode_indices = sorted(set(episode_indices))
    result = []
    
    for i in range(len(episode_indices)):
        start = episode_indices[i]
        while i + 1 < len(episode_indices) and episode_indices[i + 1] == start + 1:
            i += 1
        if start != episode_indices[i]:
            result.append(f"{start}-{episode_indices[i]}")
        else:
            result.append(str(start))
    
    return ", ".join(result)