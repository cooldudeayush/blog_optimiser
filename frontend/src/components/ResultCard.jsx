function ResultCard({ title, actions, className = "", children }) {
  return (
    <article className={`dashboard-card ${className}`.trim()}>
      <div className="section-header">
        <h2>{title}</h2>
        {actions}
      </div>
      {children}
    </article>
  );
}

export default ResultCard;
