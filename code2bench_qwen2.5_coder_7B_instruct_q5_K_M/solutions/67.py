from typing import List, Dict

def group_metrics_with_subprefixes(metrics: List[str]) -> Dict:
    grouped_metrics = {}
    
    for metric in metrics:
        if '/' not in metric:
            if 'charts' not in grouped_metrics:
                grouped_metrics['charts'] = {'direct_metrics': [], 'subgroups': {}}
            grouped_metrics['charts']['direct_metrics'].append(metric)
        else:
            prefix, subprefix = metric.split('/', 1)
            if prefix not in grouped_metrics:
                grouped_metrics[prefix] = {'direct_metrics': [], 'subgroups': {}}
            if subprefix not in grouped_metrics[prefix]['subgroups']:
                grouped_metrics[prefix]['subgroups'][subprefix] = []
            grouped_metrics[prefix]['subgroups'][subprefix].append(metric)
    
    for group in grouped_metrics.values():
        group['direct_metrics'].sort()
        for subgroup in group['subgroups'].values():
            subgroup.sort()
    
    if 'charts' in grouped_metrics and not grouped_metrics['charts']['direct_metrics']:
        del grouped_metrics['charts']
    
    return grouped_metrics