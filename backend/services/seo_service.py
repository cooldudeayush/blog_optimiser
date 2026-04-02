import re


def calculate_seo_breakdown(
    blog: str,
    primary_keyword: str,
    secondary_keywords: list[str],
) -> dict[str, int]:
    word_count = _count_words(blog)
    if word_count == 0:
        return {
            "keyword_density": 0,
            "heading_structure": 0,
            "readability": 0,
            "secondary_keywords": 0,
            "title_optimization": 0,
            "intro_optimization": 0,
            "faq_section": 0,
            "cta_strength": 0,
            "content_length": 0,
            "total": 0,
        }

    breakdown = {
        "keyword_density": _score_keyword_density(blog, primary_keyword, word_count),
        "heading_structure": _score_headings(blog),
        "readability": _score_readability(blog, word_count),
        "secondary_keywords": _score_secondary_keywords(blog, secondary_keywords),
        "title_optimization": _score_title(blog, primary_keyword),
        "intro_optimization": _score_intro(blog, primary_keyword),
        "faq_section": _score_faq(blog),
        "cta_strength": _score_cta(blog),
        "content_length": _score_length(word_count),
    }
    breakdown["total"] = min(100, max(0, sum(breakdown.values())))
    return breakdown


def calculate_seo_score(
    blog: str,
    primary_keyword: str,
    secondary_keywords: list[str],
) -> int:
    return calculate_seo_breakdown(blog, primary_keyword, secondary_keywords)["total"]


def _score_keyword_density(blog: str, primary_keyword: str, word_count: int) -> int:
    occurrences = blog.lower().count(primary_keyword.lower())
    density = (occurrences / word_count) * 100

    if 0.8 <= density <= 2.2:
        return 22
    if 0.4 <= density < 0.8 or 2.2 < density <= 3.0:
        return 16
    if occurrences > 0:
        return 8
    return 0


def _score_headings(blog: str) -> int:
    h1_count = len(re.findall(r"^#\s+", blog, flags=re.MULTILINE))
    h2_count = len(re.findall(r"^##\s+", blog, flags=re.MULTILINE))
    h3_count = len(re.findall(r"^###\s+", blog, flags=re.MULTILINE))
    heading_total = h1_count + h2_count + h3_count

    if h1_count >= 1 and h2_count >= 4 and h3_count >= 2:
        return 20
    if h1_count >= 1 and heading_total >= 6:
        return 15
    if heading_total >= 4:
        return 10
    return 4


def _score_readability(blog: str, word_count: int) -> int:
    sentences = re.split(r"[.!?]+", blog)
    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]
    sentence_count = max(1, len(sentences))
    average_sentence_length = word_count / sentence_count

    if 10 <= average_sentence_length <= 20:
        return 12
    if 8 <= average_sentence_length < 24:
        return 9
    return 5


def _score_secondary_keywords(blog: str, secondary_keywords: list[str]) -> int:
    hits = sum(1 for keyword in secondary_keywords if keyword.lower() in blog.lower())

    if hits >= 4:
        return 12
    if hits >= 2:
        return 8
    if hits == 1:
        return 4
    return 0


def _score_title(blog: str, primary_keyword: str) -> int:
    lines = [line.strip() for line in blog.splitlines() if line.strip()]
    if not lines:
        return 0

    first_line = lines[0]
    if first_line.startswith("# ") and primary_keyword.lower() in first_line.lower():
        return 10
    if first_line.startswith("# "):
        return 6
    return 0


def _score_intro(blog: str, primary_keyword: str) -> int:
    lowered = blog.lower()
    keyword_index = lowered.find(primary_keyword.lower())
    if keyword_index == -1:
        return 0

    if keyword_index <= 250:
        return 8
    if keyword_index <= 500:
        return 5
    return 0


def _score_faq(blog: str) -> int:
    lowered = blog.lower()
    if "## faq" in lowered or "## frequently asked questions" in lowered:
        return 8
    if "faq" in lowered or "frequently asked questions" in lowered:
        return 4
    return 0


def _score_cta(blog: str) -> int:
    lowered = blog.lower()
    cta_terms = [
        "call to action",
        "get started",
        "learn more",
        "try",
        "contact us",
        "start today",
        "take the next step",
    ]
    hits = sum(1 for term in cta_terms if term in lowered)
    if hits >= 2:
        return 4
    if hits == 1:
        return 2
    return 0


def _score_length(word_count: int) -> int:
    if word_count >= 900:
        return 4
    if word_count >= 600:
        return 2
    return 0


def _count_words(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))
