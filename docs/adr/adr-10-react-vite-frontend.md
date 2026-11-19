# ADR-10: React Vite Frontend Architecture and Tailwind v4 Styling

## Status
Accepted

## Context
Lumen requires a responsive, high-performance web interface for uploading documents, viewing
structured summaries, and engaging in multi-turn conversational Q&A with real-time citations.

## Decision
1. Use React 19 with Vite for ultra-fast Hot Module Replacement (HMR) and optimized build bundles.
2. Utilize TailwindCSS v4 for utility-first styling with modern dark mode aesthetic.
3. Maintain modular component architecture: `Navbar`, `UploadArea`, `SummaryCard`, `ChatInterface`.

## Consequences
- Fast initial page load (<200ms) and lightweight static bundle distribution.
- Clean separation between presentation layer and backend REST API.
- Consistent visual language and responsive design across desktop and tablet viewports.
