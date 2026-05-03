import { useState, useRef, useEffect } from 'react'
import { chatWithDocument } from '../api'
import Message, { TypingIndicator } from './Message'

export default function ChatInterface({ sessionId }) {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const endRef = useRef(null)
  const inputRef = useRef(null)

  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages, loading])
  useEffect(() => { inputRef.current?.focus() }, [])

  const send = async () => {
    const q = input.trim()
    if (!q || loading) return
    setError(null)
    setInput('')

    const userMsg = { role: 'user', content: q }
    setMessages(prev => [...prev, userMsg])

    const history = [...messages, userMsg]
      .filter(m => m.role === 'user' || m.role === 'assistant')
      .slice(-6)
      .map(m => ({ role: m.role, content: m.content }))

    setLoading(true)
    try {
      const res = await chatWithDocument(q, sessionId, history)
      setMessages(prev => [...prev, { role: 'assistant', content: res.answer, sources: res.sources, isNew: true }])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
      inputRef.current?.focus()
    }
  }

  return (
    <div className="h-full flex flex-col">
      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-6 py-5">
        {messages.length === 0 ? (
          <div className="h-full flex flex-col items-center justify-center text-center">
            <div className="w-12 h-12 rounded-xl bg-bg-elevated border border-border flex items-center justify-center mb-4">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                   className="text-accent" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                <path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z" />
              </svg>
            </div>
            <h3 className="text-base font-semibold text-text-primary mb-1">Chat with your document</h3>
            <p className="text-sm text-text-muted max-w-sm mb-6">
              Ask anything — answers are cited with exact page numbers.
            </p>
            <div className="flex flex-wrap gap-2 justify-center">
              {['What is this document about?', 'Key findings?', 'Summarize the methodology'].map(s => (
                <button key={s} onClick={() => { setInput(s); inputRef.current?.focus() }}
                  className="px-3 py-1.5 text-xs rounded-lg bg-bg-elevated border border-border
                             text-text-secondary hover:text-accent hover:border-accent-bold/30
                             transition-colors cursor-pointer">
                  {s}
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="space-y-4 max-w-none">
            {messages.map((m, i) => (
              <Message key={i} role={m.role} content={m.content} sources={m.sources} isNew={m.isNew} />
            ))}
            {loading && <TypingIndicator />}
            <div ref={endRef} />
          </div>
        )}
      </div>

      {/* Error */}
      {error && (
        <div className="mx-6 mb-2 px-3 py-2 rounded-lg bg-error/10 text-error text-xs text-center anim-fade">
          {error}
        </div>
      )}

      {/* Input */}
      <div className="border-t border-border px-6 py-4">
        <div className="flex items-end gap-3">
          <textarea
            ref={inputRef}
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send() } }}
            placeholder="Ask a question…"
            rows={1}
            disabled={loading}
            className="flex-1 resize-none bg-bg-elevated border border-border rounded-xl
                       px-4 py-3 text-sm text-text-primary placeholder-text-muted
                       focus:outline-none focus:border-accent-bold/50 focus:ring-1 focus:ring-accent-bold/20
                       disabled:opacity-40 transition-colors"
            style={{ minHeight: 44, maxHeight: 120 }}
            onInput={e => { e.target.style.height = 'auto'; e.target.style.height = Math.min(e.target.scrollHeight, 120) + 'px' }}
          />
          <button onClick={send} disabled={!input.trim() || loading}
            className="h-11 w-11 rounded-xl flex items-center justify-center shrink-0
                       bg-accent-bold text-white hover:bg-accent active:scale-95
                       disabled:opacity-25 disabled:cursor-not-allowed
                       transition-all cursor-pointer">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                 strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
              <line x1="22" y1="2" x2="11" y2="13" />
              <polygon points="22,2 15,22 11,13 2,9" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  )
}
