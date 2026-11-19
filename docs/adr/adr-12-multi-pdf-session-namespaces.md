# ADR-12: Multi-PDF Session Namespace Partition Strategy

## Status
Accepted

## Context
Users frequently need to analyze dossiers composed of multiple related PDF documents (e.g., an annual
report, financial statement, and earnings release) in a single unified conversation session.

## Decision
1. Allow multiple PDF documents to be uploaded and ingested into the same session collection.
2. Tag every chunk metadata with both source `filename` and `page_number`.
3. Support source aggregation in citations indicating multi-document attribution.

## Consequences
- Seamless cross-document comparative analysis in a single chat dialogue.
- Users can query relationships and discrepancies between different files.
- Citations clearly distinguish which specific file each claim originated from.
