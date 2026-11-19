# Lumen CLI User Manual

Lumen provides a full-featured terminal interface (`lumen`) for local PDF document analysis,
structured summarization, and interactive question-answering without running the web UI.

## Installation

Install Lumen in editable mode to register the CLI binary:
```bash
pip install -e .
```

Verify installation:
```bash
lumen --help
```

## Available Subcommands

### 1. `lumen parse`
Extract and inspect page-by-page text:
```bash
lumen parse path/to/document.pdf --preview-chars 300
```

### 2. `lumen summarize`
Generate executive JSON summary via Groq LPU inference:
```bash
lumen summarize path/to/document.pdf
```

### 3. `lumen ask`
Query document using dense vector search and grounded citations:
```bash
lumen ask path/to/document.pdf -q "What was the total operating income?"
```

### 4. `lumen verify-env`
Validate local Python runtime and dependencies:
```bash
lumen verify-env
```
