def identify_content_gaps(
    keyword: str,
    intent: str,
    competitors: list[dict[str, object]],
) -> list[str]:
    competitor_headings = {
        _normalize_topic(heading)
        for competitor in competitors
        for heading in competitor.get("headings", [])
    }

    recommended_topics = [
        f"{keyword.title()} checklist",
        f"{keyword.title()} mistakes to avoid",
        f"How to measure results with {keyword.title()}",
        f"{keyword.title()} FAQ",
    ]

    if intent == "Comparison":
        recommended_topics.extend(
            [
                "Decision framework for choosing the best option",
                "Side-by-side comparison summary",
            ]
        )
    elif intent == "Transactional":
        recommended_topics.extend(
            [
                "Buying criteria and budget planning",
                "What features matter most before purchase",
            ]
        )
    else:
        recommended_topics.extend(
            [
                "Beginner-friendly step-by-step plan",
                "Real-world examples and outcomes",
            ]
        )

    gaps: list[str] = []
    for topic in recommended_topics:
        if _normalize_topic(topic) not in competitor_headings:
            gaps.append(topic)

    return gaps[:6]


def _normalize_topic(value: str) -> str:
    return " ".join(value.lower().split())
