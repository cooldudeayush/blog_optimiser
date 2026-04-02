from __future__ import annotations

from html import unescape
from urllib import error, parse, request

from bs4 import BeautifulSoup


SEARCH_URL = "https://html.duckduckgo.com/html/"
REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}
MAX_COMPETITORS = 4
MAX_HEADINGS = 8
MAX_PARAGRAPHS = 4
MAX_RAW_PARAGRAPHS = 12


def analyze_competitors(keyword: str, intent: str | None = None) -> list[dict[str, object]]:
    del intent

    try:
        search_results = _search_competitor_urls(f"{keyword} blog")
    except RuntimeError:
        return _fallback_competitors(keyword)

    competitors: list[dict[str, object]] = []

    for index, result in enumerate(search_results[:MAX_COMPETITORS], start=1):
        page_data = _fetch_page_details(result["url"])
        if not page_data:
            continue

        competitors.append(
            {
                "name": f"Competitor Blog {index}",
                "title": page_data["title"],
                "url": result["url"],
                "headings": page_data["headings"],
                "content_preview": page_data["content_preview"],
                "paragraphs": page_data["paragraphs"],
            }
        )

    if competitors:
        return competitors

    return _fallback_competitors(keyword)


def _search_competitor_urls(keyword: str) -> list[dict[str, str]]:
    query = parse.urlencode({"q": keyword})
    html = _fetch_html(f"{SEARCH_URL}?{query}")
    soup = BeautifulSoup(html, "html.parser")

    results: list[dict[str, str]] = []
    seen_urls: set[str] = set()

    for anchor in soup.select("a.result__a, a[data-testid='result-title-a']"):
        href = anchor.get("href", "").strip()
        url = _normalize_result_url(href)
        title = _clean_text(anchor.get_text(" ", strip=True))

        if not url or not title or url in seen_urls:
            continue

        seen_urls.add(url)
        results.append({"title": title, "url": url})

    return results


def _fetch_page_details(url: str) -> dict[str, object] | None:
    try:
        html = _fetch_html(url)
    except RuntimeError:
        return None

    soup = BeautifulSoup(html, "html.parser")
    title = _extract_title(soup)
    headings = _extract_headings(soup)
    content_preview = _extract_content_preview(soup)
    paragraphs = _extract_paragraphs(soup)

    if not title or not headings:
        return None

    return {
        "title": title,
        "headings": headings,
        "content_preview": content_preview,
        "paragraphs": paragraphs,
    }


def _fetch_html(url: str) -> str:
    http_request = request.Request(url, headers=REQUEST_HEADERS, method="GET")

    try:
        with request.urlopen(http_request, timeout=20) as response:
            return response.read().decode("utf-8", errors="ignore")
    except error.URLError as exc:
        raise RuntimeError(f"Could not fetch web content from {url}") from exc


def _normalize_result_url(href: str) -> str:
    if not href:
        return ""

    parsed = parse.urlparse(href)
    if parsed.scheme in {"http", "https"}:
        return href

    if href.startswith("//"):
        return f"https:{href}"

    if "uddg=" in href:
        query = parse.parse_qs(parsed.query)
        encoded_target = query.get("uddg", [""])[0]
        return parse.unquote(encoded_target)

    return ""


def _extract_title(soup: BeautifulSoup) -> str:
    if soup.title and soup.title.string:
        return _clean_text(soup.title.string)

    heading = soup.find(["h1", "h2"])
    return _clean_text(heading.get_text(" ", strip=True)) if heading else ""


def _extract_headings(soup: BeautifulSoup) -> list[str]:
    headings: list[str] = []
    seen: set[str] = set()

    for heading in soup.find_all(["h1", "h2", "h3"]):
        text = _clean_text(heading.get_text(" ", strip=True))
        if len(text) < 4 or text.lower() in seen:
            continue

        seen.add(text.lower())
        headings.append(text)

        if len(headings) >= MAX_HEADINGS:
            break

    return headings


def _extract_content_preview(soup: BeautifulSoup) -> list[str]:
    paragraphs = _extract_paragraphs(soup)
    return paragraphs[:MAX_PARAGRAPHS]


def _extract_paragraphs(soup: BeautifulSoup) -> list[str]:
    paragraphs: list[str] = []

    for paragraph in soup.find_all("p"):
        text = _clean_text(paragraph.get_text(" ", strip=True))
        if len(text) < 80:
            continue

        paragraphs.append(text)
        if len(paragraphs) >= MAX_RAW_PARAGRAPHS:
            break

    return paragraphs


def _clean_text(value: str) -> str:
    return " ".join(unescape(value).split())


def _fallback_competitors(keyword: str) -> list[dict[str, object]]:
    keyword_title = keyword.title()
    return [
        {
            "name": "Competitor Blog 1",
            "title": f"The Complete Guide to {keyword_title}",
            "url": "",
            "headings": [
                f"What Is {keyword_title}?",
                f"Benefits of {keyword_title}",
                f"How to Start with {keyword_title}",
            ],
            "content_preview": [],
            "paragraphs": [],
        },
        {
            "name": "Competitor Blog 2",
            "title": f"{keyword_title} Best Practices for Fast Results",
            "url": "",
            "headings": [
                "Common mistakes to avoid",
                "Quick wins and easy fixes",
                "Recommended tools and workflows",
            ],
            "content_preview": [],
            "paragraphs": [],
        },
    ]
