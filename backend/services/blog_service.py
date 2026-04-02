from services.ollama_service import generate_text


def generate_blog(
    keyword: str,
    keyword_insights: dict[str, list[str] | str],
    intent: str,
    competitors: list[dict[str, object]],
    gaps: list[str],
    retrieved_sections: list[dict[str, object]],
) -> str:
    primary = keyword_insights["primary"]
    secondary = ", ".join(keyword_insights["secondary"])
    long_tail = ", ".join(keyword_insights["long_tail"])
    gap_text = ", ".join(gaps) if gaps else "No major gaps identified"
    competitor_context = _build_competitor_context(competitors)
    retrieved_context = _build_retrieved_context(retrieved_sections)

    prompt = (
        "Write a human-like, SEO-optimized blog post in Markdown format.\n"
        f"Main keyword: {primary}\n"
        f"Search intent: {intent}\n"
        f"Secondary keywords: {secondary}\n"
        f"Long-tail keywords: {long_tail}\n"
        f"Competitor research summary:\n{competitor_context}\n"
        f"Retrieved evidence from competitor articles:\n{retrieved_context}\n"
        f"Content gaps to cover: {gap_text}\n\n"
        "Requirements:\n"
        "- Start with a single H1 title containing the main keyword.\n"
        "- Include an introduction paragraph that mentions the main keyword in the first 2 sentences.\n"
        "- Use at least 4 H2 headings and at least 2 H3 headings.\n"
        "- Include practical advice and examples.\n"
        f"- Naturally include at least 3 of these secondary keywords: {secondary}.\n"
        "- Use the retrieved evidence for factual grounding, but do not copy wording.\n"
        "- Include a dedicated FAQ section with the heading '## FAQ'.\n"
        "- End with a strong call to action section that tells the reader to take a next step.\n"
        "- Target roughly 700 to 1100 words.\n"
        "- Keep the tone natural, engaging, and easy to read.\n"
        f"- Make the content clearly relevant to the keyword '{keyword}'."
    )

    return generate_text(prompt)


def _build_competitor_context(competitors: list[dict[str, object]]) -> str:
    if not competitors:
        return "No competitor pages were retrieved."

    summaries: list[str] = []
    for competitor in competitors[:4]:
        title = competitor.get("title", "Untitled competitor")
        headings = competitor.get("headings", [])
        heading_text = ", ".join(headings[:5]) if headings else "No headings extracted"
        summaries.append(f"- {title}: {heading_text}")

    return "\n".join(summaries)


def _build_retrieved_context(retrieved_sections: list[dict[str, object]]) -> str:
    if not retrieved_sections:
        return "No retrieved sections were available."

    summaries: list[str] = []
    for section in retrieved_sections[:5]:
        title = section.get("title", "Untitled source")
        score = section.get("score", 0)
        text = section.get("text", "")
        summaries.append(f"- {title} (score {score}): {text}")

    return "\n".join(summaries)
