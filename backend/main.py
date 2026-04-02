from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from services.blog_service import generate_blog as generate_structured_blog
from services.competitor_service import analyze_competitors
from services.explanation_service import build_ranking_explanation
from services.gap_service import identify_content_gaps
from services.intent_service import detect_search_intent
from services.keyword_service import expand_keywords
from services.rag_service import retrieve_relevant_sections
from services.seo_service import calculate_seo_breakdown, calculate_seo_score


app = FastAPI(
    title="AI SEO Blog Generator",
    description="Minimal FastAPI backend for the local SEO blog generator.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check() -> str:
    return "API working"


@app.get("/generate")
def generate_blog(keyword: str = Query(..., min_length=1)) -> dict[str, object]:
    keyword_insights = expand_keywords(keyword)
    intent = detect_search_intent(keyword)
    competitors = analyze_competitors(keyword, intent)
    retrieved_sections = retrieve_relevant_sections(keyword, competitors)
    gaps = identify_content_gaps(keyword, intent, competitors)

    try:
        blog = generate_structured_blog(
            keyword,
            keyword_insights,
            intent,
            competitors,
            gaps,
            retrieved_sections,
        )
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    seo_score = calculate_seo_score(
        blog,
        keyword_insights["primary"],
        keyword_insights["secondary"],
    )
    seo_breakdown = calculate_seo_breakdown(
        blog,
        keyword_insights["primary"],
        keyword_insights["secondary"],
    )
    ranking_explanation = build_ranking_explanation(
        keyword,
        intent,
        gaps,
        seo_score,
        competitors,
        retrieved_sections,
    )

    return {
        "keyword_insights": keyword_insights,
        "intent": intent,
        "competitors": competitors,
        "retrieved_sections": retrieved_sections,
        "gaps": gaps,
        "blog": blog,
        "seo_score": seo_score,
        "seo_breakdown": seo_breakdown,
        "ranking_explanation": ranking_explanation,
    }
