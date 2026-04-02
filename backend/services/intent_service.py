TRANSACTIONAL_TERMS = {
    "buy",
    "price",
    "pricing",
    "tool",
    "tools",
    "service",
    "services",
    "hire",
    "agency",
    "software",
}

COMPARISON_TERMS = {
    "vs",
    "versus",
    "compare",
    "comparison",
    "alternative",
    "alternatives",
    "best",
    "top",
    "review",
    "reviews",
}


def detect_search_intent(keyword: str) -> str:
    normalized = keyword.lower()
    terms = set(normalized.split())

    if terms & COMPARISON_TERMS:
        return "Comparison"

    if terms & TRANSACTIONAL_TERMS:
        return "Transactional"

    return "Informational"
