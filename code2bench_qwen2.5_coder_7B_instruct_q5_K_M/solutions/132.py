from typing import List

def extract_context_factors(user_query: str) -> List[str]:
    technology_keywords = {
        "ai": "Artificial Intelligence",
        "ml": "Machine Learning",
        "deep learning": "Deep Learning"
    }
    complexity_keywords = {
        "complex": "Complexity",
        "difficult": "Difficulty",
        "complicated": "Complication"
    }

    context_factors = []
    query_lower = user_query.lower()

    for keyword, factor in technology_keywords.items():
        if keyword in query_lower:
            context_factors.append(factor)

    for keyword, factor in complexity_keywords.items():
        if keyword in query_lower:
            context_factors.append(factor)

    return context_factors