export default function LoadingSpinner({ message = 'Processing…' }) {
  return (
    <div className="flex flex-col items-center justify-center gap-4 py-12 anim-fade">
      <div className="relative w-10 h-10">
        <div className="absolute inset-0 rounded-full border-2 border-border" />
        <div className="absolute inset-0 rounded-full border-2 border-transparent border-t-accent"
             style={{ animation: 'spin 1s linear infinite' }} />
      </div>
      <p className="text-sm text-text-secondary">{message}</p>
    </div>
  )
}
