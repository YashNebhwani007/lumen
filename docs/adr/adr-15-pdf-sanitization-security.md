# ADR-15: Secure PDF Sanitization and JavaScript Execution Disarming

## Status
Accepted

## Context
PDF documents can embed malicious executable code, JavaScript macros, external link beacons,
or exploit parser vulnerabilities in underlying rendering libraries.

## Decision
1. Rely on PyMuPDF's secure text-only extraction routines (`get_text("text")`), ignoring active scripts.
2. Do not render PDF files to HTML/DOM on the client or server; treat PDFs strictly as text corpora.
3. Validate magic file headers (`%PDF-`) to reject disguised malicious binaries.

## Consequences
- Completely neutralizes embedded PDF JavaScript exploits and malware vectors.
- Eliminates Cross-Site Scripting (XSS) risks from user-supplied document payloads.
- Maintains compliance with enterprise enterprise security standards for file handling.
