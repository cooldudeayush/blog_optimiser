from __future__ import annotations

import math

from services.ollama_service import embed_texts


CHUNK_WORDS = 120
CHUNK_OVERLAP = 30
TOP_K = 5


def retrieve_relevant_sections(
    keyword: str,
    competitors: list[dict[str, object]],
) -> list[dict[str, object]]:
    chunks = _build_chunks(competitors)
    if not chunks:
        return []

    chunk_texts = [chunk["text"] for chunk in chunks]
    chunk_embeddings = embed_texts(chunk_texts)
    query_embedding = embed_texts([keyword])[0]

    scored_sections: list[dict[str, object]] = []
    for chunk, embedding in zip(chunks, chunk_embeddings):
        score = _cosine_similarity(query_embedding, embedding)
        scored_sections.append(
            {
                "competitor": chunk["competitor"],
                "title": chunk["title"],
                "url": chunk["url"],
                "text": chunk["text"],
                "score": round(score, 4),
            }
        )

    scored_sections.sort(key=lambda item: item["score"], reverse=True)
    return scored_sections[:TOP_K]


def _build_chunks(competitors: list[dict[str, object]]) -> list[dict[str, str]]:
    chunks: list[dict[str, str]] = []

    for competitor in competitors:
        title = str(competitor.get("title", ""))
        paragraphs = competitor.get("paragraphs", [])
        headings = competitor.get("headings", [])
        url = str(competitor.get("url", ""))
        competitor_name = str(competitor.get("name", "Competitor"))

        source_blocks: list[str] = []
        if headings:
            source_blocks.append("Headings: " + " | ".join(str(heading) for heading in headings[:6]))
        if paragraphs:
            source_blocks.extend(str(paragraph) for paragraph in paragraphs)

        if not source_blocks:
            continue

        combined_text = "\n".join(source_blocks)
        for chunk_text in _chunk_text(combined_text):
            chunks.append(
                {
                    "competitor": competitor_name,
                    "title": title,
                    "url": url,
                    "text": chunk_text,
                }
            )

    return chunks


def _chunk_text(text: str) -> list[str]:
    words = text.split()
    if not words:
        return []

    chunks: list[str] = []
    start = 0

    while start < len(words):
        end = min(len(words), start + CHUNK_WORDS)
        chunk = " ".join(words[start:end]).strip()
        if chunk:
            chunks.append(chunk)

        if end >= len(words):
            break

        start = max(start + CHUNK_WORDS - CHUNK_OVERLAP, start + 1)

    return chunks


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    dot_product = sum(x * y for x, y in zip(a, b))
    a_norm = math.sqrt(sum(x * x for x in a))
    b_norm = math.sqrt(sum(y * y for y in b))

    if a_norm == 0 or b_norm == 0:
        return 0.0

    return dot_product / (a_norm * b_norm)
