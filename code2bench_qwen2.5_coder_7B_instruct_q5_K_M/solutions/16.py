from typing import Dict, Any

def generate_summary(report_data: Dict[str, Any]) -> Dict[str, Any]:
    summary = {
        'total_tools': len(report_data),
        'tools_completed': 0,
        'critical_issues': 0,
        'recommendations': [],
        'overall_status': '❓ NO RESULTS'
    }

    for tool, result in report_data.items():
        if result['status'] == 'completed':
            summary['tools_completed'] += 1
        if tool == 'atheris' and result.get('crashes_found', 0) > 0:
            summary['critical_issues'] += 1
            summary['recommendations'].append(f"Review crashes in {tool}.")
        elif tool == 'schemathesis' and result.get('failures', 0) > 0:
            summary['critical_issues'] += 1
            summary['recommendations'].append(f"Address failures in {tool}.")

    if summary['total_tools'] == summary['tools_completed']:
        summary['overall_status'] = '✅ PASS'
    elif summary['critical_issues'] > 0:
        summary['overall_status'] = '❌ CRITICAL ISSUES FOUND'
    else:
        summary['overall_status'] = '⚠️ PARTIAL'

    return summary