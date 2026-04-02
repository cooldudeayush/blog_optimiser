def build_ranking_explanation(
    keyword: str,
    intent: str,
    gaps: list[str],
    seo_score: int,
    competitors: list[dict[str, list[str] | str]],
    retrieved_sections: list[dict[str, object]],
) -> str:
    competitor_count = len(competitors)
    highlighted_gaps = ", ".join(gaps[:3]) if gaps else "key user questions"
    evidence_count = len(retrieved_sections)

    return (
        f"This blog is positioned to rank better for '{keyword}' because it matches "
        f"{intent.lower()} intent, covers gaps that {competitor_count} competitor posts "
        f"did not fully address, and is structured for SEO with headings, FAQs, and a CTA. "
        f"It is also grounded in {evidence_count} retrieved competitor sections rather than "
        "only title-level analysis. "
        f"It improves topical depth by adding {highlighted_gaps}. "
        f"The estimated SEO score of {seo_score}/100 reflects balanced keyword usage, "
        "clear structure, and readable content."
    )
