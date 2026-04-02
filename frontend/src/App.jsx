import { useState } from "react";
import ReactMarkdown from "react-markdown";
import InsightsOverview from "./components/InsightsOverview";
import LoadingCard from "./components/LoadingCard";
import ResultCard from "./components/ResultCard";
import { downloadTextFile } from "./utils/download";

const API_BASE_URL = "http://localhost:8000";

const initialData = null;

function App() {
  const [keyword, setKeyword] = useState("");
  const [result, setResult] = useState(initialData);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const [copyState, setCopyState] = useState("Copy");
  const [downloadState, setDownloadState] = useState("Download");

  const handleGenerate = async () => {
    if (!keyword.trim()) {
      setError("Please enter a keyword before generating.");
      return;
    }

    setIsLoading(true);
    setError("");
    setCopyState("Copy");
    setDownloadState("Download");

    try {
      const response = await fetch(
        `${API_BASE_URL}/generate?keyword=${encodeURIComponent(keyword.trim())}`,
      );
      const data = await response.json().catch(() => null);

      if (!response.ok) {
        throw new Error(data?.detail || "Could not generate the blog.");
      }

      if (!data) {
        throw new Error("The backend returned an invalid response.");
      }

      setResult(data);
    } catch (requestError) {
      setResult(null);
      setError(requestError.message || "Something went wrong.");
    } finally {
      setIsLoading(false);
    }
  };

  const handleCopy = async () => {
    if (!result?.blog) {
      return;
    }

    try {
      await navigator.clipboard.writeText(result.blog);
      setCopyState("Copied");
      window.setTimeout(() => setCopyState("Copy"), 1500);
    } catch {
      setCopyState("Failed");
      window.setTimeout(() => setCopyState("Copy"), 1500);
    }
  };

  const handleDownload = () => {
    if (!result?.blog) {
      return;
    }

    const fileSafeKeyword = keyword.trim().toLowerCase().replace(/\s+/g, "-") || "blog";
    downloadTextFile(`${fileSafeKeyword}-blog.txt`, result.blog);
    setDownloadState("Downloaded");
    window.setTimeout(() => setDownloadState("Download"), 1500);
  };

  return (
    <main className="app-shell">
      <div className="page-frame">
        <section className="hero-card">
          <div className="hero-copy">
            <p className="eyebrow">AI SEO Blog Generator</p>
            <h1>Turn one keyword into a rank-ready content brief and blog draft.</h1>
            <p className="subtitle">
              Analyze competitor themes, find content gaps, estimate SEO strength,
              and generate a polished Markdown blog in one local workflow.
            </p>
          </div>

          <div className="input-panel">
            <label className="field-label" htmlFor="keyword">
              Target keyword
            </label>
            <div className="controls">
              <input
                id="keyword"
                type="text"
                placeholder="Enter keyword"
                value={keyword}
                onChange={(event) => setKeyword(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === "Enter") {
                    handleGenerate();
                  }
                }}
              />
              <button type="button" onClick={handleGenerate} disabled={isLoading}>
                {isLoading ? "Generating..." : "Generate"}
              </button>
            </div>
            {error ? <p className="error-text">{error}</p> : null}
          </div>
        </section>

        {isLoading ? <LoadingCard /> : null}

        {result ? (
          <section className="results-grid">
            <ResultCard title="Important Insights" className="overview-card">
              <InsightsOverview
                keywordInsights={result.keyword_insights}
                intent={result.intent}
                seoScore={result.seo_score}
                gaps={result.gaps}
              />
            </ResultCard>

            <ResultCard title="Keyword Insights" className="span-6">
              <div className="chip-group">
                <span className="chip chip-primary">{result.keyword_insights.primary}</span>
              </div>
              <p className="mini-label">Secondary Keywords</p>
              <div className="chip-group">
                {result.keyword_insights.secondary.map((item) => (
                  <span className="chip" key={item}>
                    {item}
                  </span>
                ))}
              </div>
              <p className="mini-label">Long-tail Keywords</p>
              <div className="chip-group">
                {result.keyword_insights.long_tail.map((item) => (
                  <span className="chip chip-soft" key={item}>
                    {item}
                  </span>
                ))}
              </div>
            </ResultCard>

            <ResultCard title="Search Intent" className="span-6">
              <div className="intent-badge">{result.intent}</div>
            </ResultCard>

            <ResultCard title="Competitor Topics" className="span-12">
              <div className="stack-list">
                {result.competitors.map((competitor) => (
                  <div className="stack-item" key={competitor.name}>
                    <h3>{competitor.title}</h3>
                    {competitor.url ? (
                      <a
                        className="source-link"
                        href={competitor.url}
                        target="_blank"
                        rel="noreferrer"
                      >
                        View source
                      </a>
                    ) : (
                      <p className="source-link source-link-muted">Fallback source</p>
                    )}
                    <ul>
                      {competitor.headings.map((heading) => (
                        <li key={heading}>{heading}</li>
                      ))}
                    </ul>
                    {competitor.content_preview?.length ? (
                      <div className="preview-block">
                        <p className="mini-label">Content Preview</p>
                        {competitor.content_preview.slice(0, 2).map((paragraph) => (
                          <p className="preview-text" key={paragraph}>
                            {paragraph}
                          </p>
                        ))}
                      </div>
                    ) : null}
                  </div>
                ))}
              </div>
            </ResultCard>

            <ResultCard title="Retrieved Evidence" className="span-12">
              <div className="stack-list">
                {result.retrieved_sections?.map((section) => (
                  <div className="stack-item" key={`${section.title}-${section.score}`}>
                    <h3>{section.title}</h3>
                    <div className="evidence-meta">
                      <span className="score-pill">Similarity {section.score}</span>
                      {section.url ? (
                        <a
                          className="source-link"
                          href={section.url}
                          target="_blank"
                          rel="noreferrer"
                        >
                          View source
                        </a>
                      ) : null}
                    </div>
                    <p className="preview-text">{section.text}</p>
                  </div>
                ))}
              </div>
            </ResultCard>

            <ResultCard title="Content Gaps" className="span-6">
              <ul className="simple-list">
                {result.gaps.map((gap) => (
                  <li key={gap}>{gap}</li>
                ))}
              </ul>
            </ResultCard>

            <ResultCard title="SEO Score" className="score-card span-6">
              <div className="score-ring">
                <strong>{result.seo_score}</strong>
                <span>/ 100</span>
              </div>
            </ResultCard>

            <ResultCard title="SEO Breakdown" className="span-6">
              <div className="breakdown-list">
                {Object.entries(result.seo_breakdown || {})
                  .filter(([key]) => key !== "total")
                  .map(([key, value]) => (
                    <div className="breakdown-row" key={key}>
                      <span>{formatBreakdownLabel(key)}</span>
                      <strong>{value}</strong>
                    </div>
                  ))}
              </div>
            </ResultCard>

            <ResultCard title="Ranking Explanation" className="explanation-card span-12">
              <p>{result.ranking_explanation}</p>
            </ResultCard>

            <ResultCard
              title="Final Blog"
              className="blog-card"
              actions={
                <div className="action-group">
                  <button className="copy-button" type="button" onClick={handleCopy}>
                    {copyState}
                  </button>
                  <button className="copy-button" type="button" onClick={handleDownload}>
                    {downloadState}
                  </button>
                </div>
              }
            >
              <div className="markdown-body">
                <ReactMarkdown>{result.blog}</ReactMarkdown>
              </div>
            </ResultCard>
          </section>
        ) : null}
      </div>
    </main>
  );
}

function formatBreakdownLabel(value) {
  return value
    .split("_")
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(" ");
}

export default App;
