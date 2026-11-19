# Evaluation Dataset Generation Guide

To benchmark retrieval faithfulness and citation accuracy, Lumen uses synthetic evaluation datasets
generated from real-world documents.

## Dataset Structure

Evaluation pairs are stored in JSONL format:
```json
{
  "question": "What is the primary objective of the protocol?",
  "ground_truth_answer": "To provide Byzantine fault tolerance with sub-second finality.",
  "expected_page": 4,
  "filename": "consensus_whitepaper.pdf"
}
```

## Generation Methodology

1. Parse representative target PDFs into section trees.
2. Prompt an LLM to generate 3 diverse questions per section:
   - Direct factual retrieval
   - Multi-paragraph synthesis
   - Negative (unanswerable) query
3. Validate questions against human ground truth to create evaluation baselines.
