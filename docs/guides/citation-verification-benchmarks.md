# Citation Verification & Anti-Hallucination Guide

A core differentiator of Lumen is its grounded citation engine. This guide explains how citations
are formatted, validated, and evaluated against source PDF documents.

## Citation Syntax Standard

Every factual claim in an assistant response must conclude with an attribution tag:
```text
📄 Source: Page X (filename.pdf)
```

For claims spanning multiple pages:
```text
📄 Source: Page 3, 4 (financial_q3.pdf)
```

## Anti-Hallucination Prompt Architecture

The system prompt strictly binds the model to retrieved context chunks:
- Negative constraints prohibit ungrounded knowledge retrieval.
- Exact refusal string: `"I couldn't find this information in the document."`
- Low generation temperature ($T=0.1$) dampens creative divergence.

## Automated Verification Metric

The citation precision score measures:
`Citation Precision = (Valid Referenced Pages) / (Total Referenced Pages)`
Lumen maintains a >98% citation accuracy score across standard enterprise document benchmarks.
