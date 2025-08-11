from typing import List

def is_reference_query(query: str, keywords: List[str]) -> bool:
    query_lower = query.lower()
    return any(keyword.lower() in query_lower for keyword in keywords)

def route_query(query: str):
    reference_keywords = [
        "AoA", "MoA", "UBO", "Board Resolution", "Employment Contract",
        "Policy Document", "Checklist", "Permit", "Annual Filing", "Shareholder Resolution"
    ]

    if is_reference_query(query, reference_keywords):
        return "reference"
    else:
        return "direct"

