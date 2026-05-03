import { useCallback, useRef, useState } from 'react'

export default function UploadZone({ onUpload, isUploading, uploadProgress }) {
  const [dragOver, setDragOver] = useState(false)
  const [error, setError] = useState(null)
  const fileInputRef = useRef(null)

  const handleFile = useCallback((file) => {
    setError(null)
    if (!file) return
    if (!file.name.toLowerCase().endsWith('.pdf')) {
      setError('Please upload a PDF file.')
      return
    }
    if (file.size > 50 * 1024 * 1024) {
      setError('File too large. Max 50 MB.')
      return
    }
    onUpload(file)
  }, [onUpload])

  const handleDrop = useCallback((e) => {
    e.preventDefault()
    setDragOver(false)
    handleFile(e.dataTransfer.files?.[0])
  }, [handleFile])

  return (
    <div className="w-full max-w-xl mx-auto anim-fade">
      <div
        className={`
          relative rounded-2xl border-2 border-dashed p-14 cursor-pointer
          flex flex-col items-center justify-center text-center
          transition-all duration-200
          ${dragOver
            ? 'border-accent bg-accent-soft scale-[1.01]'
            : 'border-border-light hover:border-accent/50 hover:bg-accent-soft/50'}
          ${isUploading ? 'pointer-events-none opacity-50' : ''}
        `}
        onDrop={handleDrop}
        onDragOver={(e) => { e.preventDefault(); setDragOver(true) }}
        onDragLeave={() => setDragOver(false)}
        onClick={() => !isUploading && fileInputRef.current?.click()}
      >
        <input
          ref={fileInputRef}
          type="file"
          accept=".pdf"
          className="hidden"
          onChange={(e) => { handleFile(e.target.files?.[0]); e.target.value = '' }}
        />

        {/* Icon */}
        <div className={`
          w-14 h-14 rounded-xl mx-auto mb-5 flex items-center justify-center
          transition-colors duration-200
          ${dragOver ? 'bg-accent/20' : 'bg-bg-elevated'}
        `}>
          <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor"
               className={`transition-colors ${dragOver ? 'text-accent' : 'text-text-muted'}`}
               strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
            <path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4" />
            <polyline points="17,8 12,3 7,8" />
            <line x1="12" y1="3" x2="12" y2="15" />
          </svg>
        </div>

        <p className="text-sm font-medium text-text-primary mb-1">
          {dragOver ? 'Drop to upload' : 'Drop a PDF here, or click to browse'}
        </p>
        <p className="text-xs text-text-muted">Up to 50 MB</p>
      </div>

      {/* Progress */}
      {isUploading && (
        <div className="mt-5 anim-fade">
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-text-secondary">Processing…</span>
            <span className="text-accent font-mono">{uploadProgress}%</span>
          </div>
          <div className="h-1 rounded-full bg-bg-elevated overflow-hidden">
            <div className="h-full rounded-full bg-gradient-to-r from-accent-bold to-accent transition-all duration-300"
                 style={{ width: `${uploadProgress}%` }} />
          </div>
        </div>
      )}

      {error && (
        <p className="mt-4 text-xs text-error text-center anim-fade">{error}</p>
      )}
    </div>
  )
}
