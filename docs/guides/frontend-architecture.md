# Frontend Architecture & State Flow

Lumen's frontend is built with React 19, Vite, and TailwindCSS v4, delivering an intuitive single-page
document intelligence application.

## Component Hierarchy

```text
App
 ├── Navbar (Theme toggle, GitHub link, reset button)
 ├── UploadArea (Drag & drop PDF target, upload progress bar)
 ├── SummaryCard (Structured JSON summary display: type, topics, findings)
 └── ChatInterface (Conversational dialogue, message bubbles, citation badges)
```

## State Management

- `sessionId`: UUID string identifying active document session.
- `summary`: Structured JSON payload returned upon successful PDF ingestion.
- `chatHistory`: Array of message objects (`{ role: "user" | "assistant", content, sources }`).
- `isLoading`: Boolean flag driving animated shimmer indicators.
