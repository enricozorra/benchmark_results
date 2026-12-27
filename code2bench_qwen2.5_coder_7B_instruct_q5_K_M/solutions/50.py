from typing import Dict, List, Any

def default_get_group_data_meta_info(temp_data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    if not temp_data:
        return {
            'total_samples': 0,
            'num_groups': 0,
            'avg_group_size': 0.0,
            'avg_reward': 0.0
        }

    total_samples = sum(len(samples) for samples in temp_data.values())
    num_groups = len(temp_data)
    avg_group_size = total_samples / num_groups if num_groups > 0 else 0.0

    rewards = [sample['reward'] for group in temp_data.values() for sample in group]
    avg_reward = sum(rewards) / len(rewards) if rewards else 0.0

    return {
        'total_samples': total_samples,
        'num_groups': num_groups,
        'avg_group_size': avg_group_size,
        'avg_reward': avg_reward
    }