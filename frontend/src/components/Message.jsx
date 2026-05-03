function parseContent(text) {
  const regex = /📄\s*Source:\s*(.+)$/m
  const m = text.match(regex)
  if (!m) return { body: text.trim(), citations: null }
  return { body: text.slice(0, m.index).trim(), citations: m[1].trim() }
}

export default function Message({ role, content, sources, isNew }) {
  const isUser = role === 'user'
  const { body, citations } = isUser ? { body: content, citations: null } : parseContent(content)

  // Deduplicate structured sources by page number
  const uniqueSources = sources
    ? [...new Map(sources.map(s => [`${s.page_number}`, s])).values()]
    : []

  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} ${isNew ? 'anim-fade' : ''}`}>
      <div className={`max-w-[85%] ${isUser ? '' : ''}`}>
        {/* Bubble */}
        <div className={`
          px-4 py-3 text-[14px] leading-relaxed whitespace-pre-wrap break-words
          ${isUser
            ? 'bg-accent-bold text-white rounded-2xl rounded-br-md'
            : 'bg-bg-elevated border border-border text-text-primary rounded-2xl rounded-bl-md'}
        `}>
          {body}
        </div>

        {/* Sources */}
        {!isUser && uniqueSources.length > 0 && (
          <div className="flex flex-wrap gap-1.5 mt-2 ml-1">
            {uniqueSources.map((s, i) => (
              <span key={i}
                    title={s.text_snippet}
                    className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md
                               text-[11px] font-medium bg-accent-soft text-accent border border-accent-bold/15">
                pg {s.page_number}
              </span>
            ))}
          </div>
        )}

        {/* Inline citation fallback */}
        {!isUser && !uniqueSources.length && citations && (
          <p className="text-[11px] text-accent mt-1.5 ml-1">📄 {citations}</p>
        )}
      </div>
    </div>
  )
}

export function TypingIndicator() {
  return (
    <div className="flex justify-start anim-fade">
      <div className="bg-bg-elevated border border-border rounded-2xl rounded-bl-md px-5 py-3.5 flex items-center gap-1.5">
        {[0, 1, 2].map(i => (
          <div key={i}
               className="w-1.5 h-1.5 rounded-full bg-text-muted"
               style={{ animation: `dotPulse 1.4s ease-in-out infinite ${i * 0.16}s` }} />
        ))}
      </div>
    </div>
  )
}
