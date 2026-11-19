"""
LLM module — Groq API interactions for summary generation and RAG chat.

Uses Groq's ultra-fast inference with Llama 3.3 70B.
All responses are grounded in the provided document context.
"""

import json
import logging

from groq import Groq

from .config import settings
from .prompts import (
    CHAT_SYSTEM_PROMPT as _CHAT_SYSTEM_PROMPT,
)
from .prompts import (
    SUMMARY_SYSTEM_PROMPT as _SUMMARY_SYSTEM_PROMPT,
)

logger = logging.getLogger(__name__)

# ── Groq client (singleton) ─────────────────────────────────────
_groq_client = Groq(api_key=settings.GROQ_API_KEY)


# ─────────────────────────────────────────────────────────────────
def estimate_tokens(text: str) -> int:
    """
    Heuristic token count estimator based on 4 characters per token average.

    Provides lightweight guard against exceeding model context limits.
    """
    if not text:
        return 0
    return max(1, len(text) // 4)


# 1. Summary Generation
# ─────────────────────────────────────────────────────────────────
def generate_summary(full_text: str) -> dict:
    """
    Generate a structured summary of the document text.

    Truncates to the first SUMMARY_CHAR_LIMIT characters and sends to Groq
    with JSON mode enabled for reliable parsing.

    Args:
        full_text: The full extracted text from the PDF.

    Returns:
        Dict with keys: document_type, main_topics, key_findings, one_line_summary
    """
    truncated = full_text[: settings.SUMMARY_CHAR_LIMIT]

    try:
        response = _groq_client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {"role": "system", "content": _SUMMARY_SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"Analyze and summarize this document:\n\n{truncated}",
                },
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
            max_tokens=1024,
        )

        content = response.choices[0].message.content
        summary = json.loads(content)

        # Ensure all expected keys exist
        return {
            "document_type": summary.get("document_type", "Unknown"),
            "main_topics": summary.get("main_topics", []),
            "key_findings": summary.get("key_findings", []),
            "one_line_summary": summary.get("one_line_summary", ""),
        }

    except json.JSONDecodeError:
        logger.error("Failed to parse summary JSON from Groq response")
        return {
            "document_type": "Unknown",
            "main_topics": [],
            "key_findings": [],
            "one_line_summary": (
                "Summary generation failed — the LLM returned an unparseable response."
            ),
        }
    except Exception as e:
        logger.error(f"Summary generation error: {e}")
        raise


# ─────────────────────────────────────────────────────────────────
# 2. RAG Chat Answer
# ─────────────────────────────────────────────────────────────────
def generate_answer(
    query: str,
    retrieved_chunks: list[dict],
    chat_history: list[dict] | None = None,
) -> str:
    """
    Generate an answer grounded in the retrieved document chunks.

    The system prompt strictly enforces:
      - Answer only from the provided context
      - Say "I couldn't find this" if the answer isn't present
      - Always cite page numbers and filenames

    Args:
        query:            The user's question.
        retrieved_chunks: Output of rag_pipeline.retrieve() —
                          list of {"text", "page_number", "filename"}.
        chat_history:     Optional list of {"role": "user"|"assistant", "content": "..."}.
                          Only the last 6 messages are used.

    Returns:
        The LLM's text response with page citations.
    """
    # Build context string from retrieved chunks
    if not retrieved_chunks:
        context = "(No relevant context found in the document.)"
    else:
        context_parts = []
        for i, chunk in enumerate(retrieved_chunks, 1):
            context_parts.append(
                f"[Chunk {i}] (Page {chunk['page_number']}, {chunk['filename']}):\n{chunk['text']}"
            )
        context = "\n\n".join(context_parts)

    # Build the system message with injected context
    system_message = _CHAT_SYSTEM_PROMPT.format(context=context)

    # Assemble messages: system → history (last 6) → current query
    messages = [{"role": "system", "content": system_message}]

    if chat_history:
        # Keep only the last 6 messages for context window management
        recent_history = chat_history[-6:]
        for msg in recent_history:
            if msg.get("role") in ("user", "assistant") and msg.get("content"):
                messages.append(
                    {
                        "role": msg["role"],
                        "content": msg["content"],
                    }
                )

    messages.append({"role": "user", "content": query})

    try:
        response = _groq_client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=messages,
            temperature=0.2,
            max_tokens=2048,
        )

        return response.choices[0].message.content

    except Exception as e:
        logger.error(f"Answer generation error: {e}")
        raise


# Backward-compatible alias
chat_with_document = generate_answer
