from typing import Dict, Any

def generate_summary(report_data: Dict[str, Any]) -> Dict[str, Any]:
    total_tools = len(report_data)
    tools_completed = sum(1 for tool in report_data if tool['status'] == '✅ PASS')
    critical_issues = sum(1 for tool in report_data if tool.get('crashes_found', 0) > 0 or tool.get('failures', 0) > 0)

    recommendations = []
    if critical_issues > 0:
        recommendations.append("Review the results and identify potential issues.")
    elif tools_completed == total_tools:
        recommendations.append("All fuzzing tools completed successfully.")
    else:
        recommendations.append("Some fuzzing tools failed or reported crashes.")

    overall_status = '✅ PASS' if tools_completed == total_tools and critical_issues == 0 else \
                    '❌ CRITICAL ISSUES FOUND' if critical_issues > 0 else \
                    '⚠️ PARTIAL' if tools_completed < total_tools else '❓ NO RESULTS'

    return {
        'total_tools': total_tools,
        'tools_completed': tools_completed,
        'critical_issues': critical_issues,
        'recommendations': recommendations,
        'overall_status': overall_status
    }