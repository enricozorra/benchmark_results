from typing import Dict, Any, Optional

def _extract_publication_date(result: Dict[str, Any]) -> Optional[str]:
    date_fields = ['pagemap', 'metatags', 'date']
    for field in date_fields:
        if field in result:
            if isinstance(result[field], dict):
                potential_dates = ['date', 'pubdate', 'article:published_time']
                for key in potential_dates:
                    if key in result[field]:
                        return str(result[field][key])
            elif isinstance(result[field], str):
                return result[field]
    return None