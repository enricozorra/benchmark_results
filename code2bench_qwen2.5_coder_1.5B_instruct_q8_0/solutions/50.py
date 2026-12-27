from typing import Dict, List, Any

def default_get_group_data_meta_info(temp_data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    if not temp_data:
        return {'total_samples': 0, 'num_groups': 0, 'avg_group_size': 0, 'avg_reward': 0}
    
    total_samples = sum(len(group) for group in temp_data.values())
    num_groups = len(temp_data)
    avg_group_size = total_samples / num_groups
    avg_reward = sum(sample['reward'] for sample in temp_data.values()) / total_samples
    
    return {'total_samples': total_samples, 'num_groups': num_groups, 'avg_group_size': avg_group_size, 'avg_reward': avg_reward}