function InsightsOverview({ keywordInsights, intent, seoScore, gaps }) {
  const highlightItems = [
    {
      label: "Primary keyword",
      value: keywordInsights.primary,
    },
    {
      label: "Search intent",
      value: intent,
    },
    {
      label: "Top content gap",
      value: gaps[0] || "No major gaps identified",
    },
    {
      label: "SEO score",
      value: `${seoScore}/100`,
    },
  ];

  return (
    <div className="insights-overview">
      {highlightItems.map((item) => (
        <div className="highlight-tile" key={item.label}>
          <span>{item.label}</span>
          <strong>{item.value}</strong>
        </div>
      ))}
    </div>
  );
}

export default InsightsOverview;
