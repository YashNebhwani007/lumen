import lumenLogo from '../assets/lumen-logo.png'

export default function Header({ sessionId, onNewSession }) {
  return (
    <header className="h-14 bg-bg-surface border-b border-border flex items-center justify-between px-5 shrink-0 z-50">
      {/* Left: Logo */}
      <div className="flex items-center gap-2.5">
        <img src={lumenLogo} alt="Lumen" className="w-7 h-7 rounded-lg" />
        <span className="text-[15px] font-semibold tracking-tight text-text-primary">Lumen</span>
      </div>

      {/* Right */}
      <div className="flex items-center gap-3">
        {sessionId && (
          <button
            onClick={onNewSession}
            className="h-8 px-3.5 text-xs font-medium rounded-lg
                       bg-bg-elevated text-text-secondary border border-border
                       hover:bg-bg-hover hover:text-text-primary
                       transition-all duration-150 cursor-pointer"
          >
            + New Document
          </button>
        )}
      </div>
    </header>
  )
}
