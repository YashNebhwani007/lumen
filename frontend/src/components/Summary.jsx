export default function Summary({ summary, pageCount, chunkCount, files }) {
  if (!summary) return null

  return (
    <div className="h-full flex flex-col">
      {/* Panel header */}
      <div className="h-12 px-5 flex items-center border-b border-border shrink-0">
        <h2 className="text-xs font-semibold text-text-muted uppercase tracking-widest">Summary</h2>
      </div>

      {/* Scrollable body */}
      <div className="flex-1 overflow-y-auto">
        <div className="p-5 space-y-6">

          {/* One-line summary */}
          {summary.one_line_summary && (
            <div className="rounded-xl bg-accent-soft border border-accent-bold/15 p-4 anim-fade">
              <p className="text-[13px] leading-relaxed text-text-primary">
                {summary.one_line_summary}
              </p>
            </div>
          )}

          {/* Type */}
          {summary.document_type && (
            <Section title="Type" className="anim-fade delay-1">
              <span className="inline-block px-3 py-1 rounded-md text-xs font-medium bg-accent-bold/15 text-accent border border-accent-bold/20">
                {summary.document_type}
              </span>
            </Section>
          )}

          {/* Topics */}
          {summary.main_topics?.length > 0 && (
            <Section title="Topics" className="anim-fade delay-2">
              <div className="flex flex-wrap gap-1.5">
                {summary.main_topics.map((t, i) => (
                  <span key={i} className="px-2.5 py-1 rounded-md text-xs bg-bg-elevated text-text-secondary border border-border">
                    {t}
                  </span>
                ))}
              </div>
            </Section>
          )}

          {/* Key findings */}
          {summary.key_findings?.length > 0 && (
            <Section title="Key Findings" className="anim-fade delay-3">
              <ul className="space-y-2">
                {summary.key_findings.map((f, i) => (
                  <li key={i} className="flex gap-2 text-[13px] leading-relaxed text-text-secondary">
                    <span className="text-accent shrink-0">•</span>
                    <span>{f}</span>
                  </li>
                ))}
              </ul>
            </Section>
          )}

          {/* Stats */}
          <Section title="Info" className="anim-fade delay-4">
            <div className="grid grid-cols-2 gap-2">
              <Stat label="Pages" value={pageCount} />
              <Stat label="Chunks" value={chunkCount} />
            </div>
            {files?.length > 0 && (
              <div className="mt-3 space-y-1.5">
                {files.map((f, i) => (
                  <div key={i} className="flex items-center gap-2 text-xs text-text-muted">
                    <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                         strokeWidth="2" className="text-accent shrink-0" strokeLinecap="round" strokeLinejoin="round">
                      <path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z" />
                      <polyline points="14,2 14,8 20,8" />
                    </svg>
                    <span className="truncate">{f}</span>
                  </div>
                ))}
              </div>
            )}
          </Section>

        </div>
      </div>
    </div>
  )
}

/* ── Tiny helpers ──────────────────────────────────────────── */
function Section({ title, children, className = '' }) {
  return (
    <div className={className} style={{ opacity: 0 }}>
      <h3 className="text-[10px] font-semibold uppercase tracking-widest text-text-muted mb-2.5">{title}</h3>
      {children}
    </div>
  )
}

function Stat({ label, value }) {
  return (
    <div className="rounded-lg bg-bg-elevated border border-border p-3 text-center">
      <p className="text-xl font-semibold text-text-primary">{value}</p>
      <p className="text-[10px] text-text-muted mt-0.5">{label}</p>
    </div>
  )
}
