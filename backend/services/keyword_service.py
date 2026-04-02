def expand_keywords(keyword: str) -> dict[str, list[str] | str]:
    normalized = " ".join(keyword.strip().lower().split())
    words = [word for word in normalized.split(" ") if word]

    primary_keyword = normalized

    secondary_keywords = _unique_list(
        [
            normalized,
            f"{normalized} guide",
            f"{normalized} tips",
            f"best {normalized}",
            f"{normalized} strategy",
        ]
    )

    suffixes = [
        "for beginners",
        "step by step",
        "best practices",
        "examples",
        "checklist",
    ]
    long_tail_keywords = _unique_list([f"{normalized} {suffix}" for suffix in suffixes])

    if len(words) == 1:
        secondary_keywords.append(f"{normalized} tools")
        long_tail_keywords.append(f"how to use {normalized} effectively")

    return {
        "primary": primary_keyword,
        "secondary": secondary_keywords[:5],
        "long_tail": long_tail_keywords[:6],
    }


def _unique_list(values: list[str]) -> list[str]:
    seen: set[str] = set()
    unique_values: list[str] = []

    for value in values:
        if value not in seen:
            unique_values.append(value)
            seen.add(value)

    return unique_values
