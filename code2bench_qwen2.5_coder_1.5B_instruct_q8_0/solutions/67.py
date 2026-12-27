from typing import List, Dict

def group_metrics_with_subprefixes(metrics: List[str]) -> Dict:
    result = {
        "charts": {
            "direct_metrics": [],
            "subgroups": {}
        }
    }

    for metric in metrics:
        if '/' not in metric:
            result["charts"]["direct_metrics"].append(metric)
        else:
            main_prefix, subprefixes = metric.split('/')
            if main_prefix not in result:
                result[main_prefix] = {
                    "direct_metrics": [],
                    "subgroups": {}
                }
            if subprefixes:
                if subprefixes not in result[main_prefix]["subgroups"]:
                    result[main_prefix]["subgroups"][subprefixes] = []
                result[main_prefix]["subgroups"][subprefixes].append(metric)
            else:
                result[main_prefix]["direct_metrics"].append(metric)

    # Remove the "charts" group if it has no direct metrics
    if not result["charts"]["direct_metrics"]:
        del result["charts"]

    return result