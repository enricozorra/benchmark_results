from typing import List

def extract_context_factors(user_query: str) -> List[str]:
    context_factors = []
    
    keywords = {
        "technology": ["programming", "software", "hardware"],
        "complexity": ["complicated", "difficult", "challenging"]
    }
    
    user_query = user_query.lower()
    
    for keyword, factors in keywords.items():
        if any(factor in user_query for factor in factors):
            context_factors.append(keyword)
    
    return context_factors