from typing import Dict, Any, Optional

def _extract_publication_date(result: Dict[str, Any]) -> Optional[str]:
    for field in ['pagemap', 'metatags']:
        if field in result:
            for key in ['date', 'pubdate', 'article:published_time']:
                if key in result[field]:
                    return str(result[field][key])
    return None