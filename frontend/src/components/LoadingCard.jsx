function LoadingCard() {
  return (
    <section className="loading-card">
      <div className="loader" aria-hidden="true">
        <span />
        <span />
        <span />
      </div>
      <div>
        <p className="loading-title">Analyzing competitors...</p>
        <p className="loading-subtitle">
          Expanding keywords, detecting intent, and preparing your draft.
        </p>
      </div>
    </section>
  );
}

export default LoadingCard;
