# ADR-20: Evaluation Harness Using Ragas Metrics for Faithfulness and Recall

## Status
Accepted

## Context
Quantifying RAG pipeline quality requires objective evaluation metrics measuring answer faithfulness,
context relevancy, context recall, and citation precision across diverse benchmark queries.

## Decision
1. Establish evaluation harness utilizing Ragas metrics (Faithfulness, Context Precision, Recall).
2. Create synthetic test document suites with ground-truth question-answer-citation triplets.
3. Run automated regression evaluations in CI workflows to prevent retrieval regressions.

## Consequences
- Continuous quantitative tracking of retrieval accuracy across chunking parameter updates.
- Immediate detection of prompt regressions or hallucination leakage before releases.
- Verifiable quality claims for enterprise deployments.
