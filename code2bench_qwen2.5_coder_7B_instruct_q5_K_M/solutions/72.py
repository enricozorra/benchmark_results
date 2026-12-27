from typing import List

def _generate_episode_range_string(episode_indices: List[int]) -> str:
    if not episode_indices:
        return "无"
    
    # Deduplicate and sort the list of episode indices
    episode_indices = sorted(set(episode_indices))
    
    result = []
    i = 0
    while i < len(episode_indices):
        start = episode_indices[i]
        while i + 1 < len(episode_indices) and episode_indices[i + 1] == episode_indices[i] + 1:
            i += 1
        end = episode_indices[i]
        if start == end:
            result.append(str(start))
        else:
            result.append(f"{start}-{end}")
        i += 1
    
    return ", ".join(result)