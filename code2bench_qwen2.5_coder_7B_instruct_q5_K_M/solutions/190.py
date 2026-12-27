from typing import List

def _get_manual_recommendations(operation: str, failed_components: List[str]) -> List[str]:
    base_recommendations = {
        'network_discovery': [
            'Manually test common ports using telnet or nc',
            'Check for service banners manually',
            'Use online port scanners as alternative'
        ],
        'web_discovery': [
            'Manually browse common directories',
            'Check robots.txt and sitemap.xml',
            'Use browser developer tools for endpoint discovery',
            'Consider using online port scanners'
        ],
        'vulnerability_scanning': [
            'Manually test for common vulnerabilities',
            'Check security headers using browser tools',
            'Perform manual input validation testing',
            'Try manual directory browsing',
            'Perform manual vulnerability testing'
        ],
        'subdomain_enumeration': [
            'Use online subdomain discovery tools',
            'Check certificate transparency logs',
            'Perform manual DNS queries'
        ]
    }

    additional_recommendations = {
        'nmap': ['Manually check for open ports', 'Test for service versions'],
        'gobuster': ['Manually test common directories', 'Check for hidden files and directories'],
        'nuclei': ['Manually verify vulnerabilities', 'Check for misconfigurations']
    }

    recommendations = base_recommendations.get(operation, [])

    for component in failed_components:
        if component in additional_recommendations:
            recommendations.extend(additional_recommendations[component])

    return recommendations