import { useState, useCallback } from 'react'
import Header from './components/Header'
import UploadZone from './components/UploadZone'
import Summary from './components/Summary'
import ChatInterface from './components/ChatInterface'
import LoadingSpinner from './components/LoadingSpinner'
import { uploadPDF, deleteSession } from './api'
import lumenLogo from './assets/lumen-logo.png'

export default function App() {
  const [appState, setAppState] = useState('idle')
  const [sessionId, setSessionId] = useState(null)
  const [summary, setSummary] = useState(null)
  const [filename, setFilename] = useState(null)
  const [pageCount, setPageCount] = useState(0)
  const [chunkCount, setChunkCount] = useState(0)
  const [files, setFiles] = useState([])
  const [uploadProgress, setUploadProgress] = useState(0)
  const [error, setError] = useState(null)

  const handleUpload = useCallback(async (file) => {
    setAppState('uploading')
    setUploadProgress(0)
    setError(null)

    try {
      const result = await uploadPDF(file, sessionId, (pct) => {
        setUploadProgress(Math.min(Math.round(pct * 0.5), 50))
      })

      setUploadProgress(90)
      await new Promise(r => setTimeout(r, 200))
      setUploadProgress(100)

      setSessionId(result.session_id)
      setSummary(result.summary)
      setFilename(result.filename)
      setPageCount(result.page_count)
      setChunkCount(result.chunk_count)
      setFiles(prev => [...new Set([...prev, result.filename])])

      await new Promise(r => setTimeout(r, 300))
      setAppState('ready')
    } catch (err) {
      setError(err.message)
      setAppState('idle')
    }
  }, [sessionId])

  const handleNewSession = useCallback(async () => {
    if (sessionId) { try { await deleteSession(sessionId) } catch {} }
    setAppState('idle')
    setSessionId(null)
    setSummary(null)
    setFilename(null)
    setPageCount(0)
    setChunkCount(0)
    setFiles([])
    setUploadProgress(0)
    setError(null)
  }, [sessionId])

  return (
    <div className="h-screen flex flex-col bg-bg-base overflow-hidden">
      {/* ── Header: normal flow, not fixed ─────────────────── */}
      <Header sessionId={sessionId} onNewSession={handleNewSession} />

      {/* ── Content: fills remaining height ────────────────── */}

      {/* IDLE — Landing */}
      {appState === 'idle' && (
        <main className="flex-1 flex flex-col items-center justify-center px-6 overflow-auto">
          <div className="text-center mb-10 anim-fade">
            <img src={lumenLogo} alt="Lumen" className="w-14 h-14 rounded-2xl mx-auto mb-5 anim-float" />
            <h1 className="text-4xl font-bold tracking-tight text-text-primary mb-3">
              Illuminate your <span className="bg-gradient-to-r from-accent-bold to-accent bg-clip-text text-transparent">documents</span>
            </h1>
            <p className="text-base text-text-secondary max-w-md mx-auto">
              Upload a PDF, get an AI summary, then ask questions with page-level citations.
            </p>
          </div>

          <UploadZone onUpload={handleUpload} isUploading={false} uploadProgress={0} />

          {error && (
            <p className="mt-5 text-sm text-error text-center anim-fade">{error}</p>
          )}

          <div className="mt-14 grid grid-cols-3 gap-4 max-w-lg w-full anim-fade delay-3" style={{ opacity: 0 }}>
            {[
              { icon: '⚡', label: 'Instant Summary' },
              { icon: '💬', label: 'Chat with PDF' },
              { icon: '📄', label: 'Page Citations' },
            ].map(f => (
              <div key={f.label} className="rounded-xl bg-bg-surface border border-border p-4 text-center">
                <span className="text-xl block mb-1.5">{f.icon}</span>
                <span className="text-xs text-text-muted">{f.label}</span>
              </div>
            ))}
          </div>
        </main>
      )}

      {/* UPLOADING */}
      {appState === 'uploading' && (
        <main className="flex-1 flex items-center justify-center px-6">
          <div className="w-full max-w-sm">
            <LoadingSpinner message="Analyzing your document…" />
            <div className="mt-6">
              <div className="flex justify-between text-xs mb-1.5">
                <span className="text-text-secondary">
                  {uploadProgress < 50 ? 'Uploading…' : uploadProgress < 90 ? 'Extracting & embedding…' : 'Generating summary…'}
                </span>
                <span className="text-accent font-mono">{uploadProgress}%</span>
              </div>
              <div className="h-1 rounded-full bg-bg-elevated overflow-hidden">
                <div className="h-full rounded-full bg-gradient-to-r from-accent-bold to-accent transition-all duration-300"
                     style={{ width: `${uploadProgress}%` }} />
              </div>
            </div>
          </div>
        </main>
      )}

      {/* READY — Summary + Chat, side by side, fills all remaining space */}
      {appState === 'ready' && (
        <div className="flex-1 flex min-h-0">
          {/* Left: Summary sidebar */}
          <aside className="w-[340px] shrink-0 bg-bg-surface border-r border-border hidden lg:flex flex-col min-h-0">
            <Summary summary={summary} pageCount={pageCount} chunkCount={chunkCount} files={files} />

            {/* Add more PDFs */}
            <div className="px-5 py-3 border-t border-border shrink-0">
              <label className="flex items-center justify-center gap-2 h-9 rounded-lg text-xs font-medium
                                border border-dashed border-border text-text-muted
                                hover:border-accent-bold/40 hover:text-accent transition-colors cursor-pointer">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5"
                     strokeLinecap="round" strokeLinejoin="round">
                  <line x1="12" y1="5" x2="12" y2="19" /><line x1="5" y1="12" x2="19" y2="12" />
                </svg>
                Add PDF
                <input type="file" accept=".pdf" className="hidden"
                       onChange={e => { if (e.target.files?.[0]) handleUpload(e.target.files[0]); e.target.value = '' }} />
              </label>
            </div>
          </aside>

          {/* Right: Chat — takes ALL remaining space */}
          <section className="flex-1 flex flex-col min-h-0 min-w-0">
            <ChatInterface sessionId={sessionId} />
          </section>
        </div>
      )}
    </div>
  )
}
