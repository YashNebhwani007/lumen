"""
Lumen Command-Line Interface (CLI).
Provides terminal commands for local document parsing, summarization, and RAG Q&A.
"""

import argparse
import json
import sys
import uuid
from pathlib import Path

from backend.app.llm import chat_with_document, generate_summary
from backend.app.rag_pipeline import (
    chunk_document,
    delete_session,
    embed_and_store,
    parse_pdf,
    retrieve,
)


def handle_parse(args: argparse.Namespace) -> int:
    """Execute text extraction on specified PDF."""
    path = Path(args.pdf_path)
    if not path.exists():
        print(f"Error: File '{args.pdf_path}' does not exist.", file=sys.stderr)
        return 1
    pages = parse_pdf(str(path))
    print(f"Extracted {len(pages)} pages with text from {path.name}:")
    for p in pages:
        print(f"--- Page {p['page_number']} ---")
        preview = p["text"][: args.preview_chars] if args.preview_chars else p["text"]
        print(preview)
    return 0


def handle_summarize(args: argparse.Namespace) -> int:
    """Generate structured summary for specified PDF."""
    path = Path(args.pdf_path)
    if not path.exists():
        print(f"Error: File '{args.pdf_path}' does not exist.", file=sys.stderr)
        return 1
    pages = parse_pdf(str(path))
    if not pages:
        print("Error: No extractable text found in PDF.", file=sys.stderr)
        return 1
    full_text = "\n\n".join(p["text"] for p in pages)
    summary = generate_summary(full_text)
    print(json.dumps(summary, indent=2))
    return 0


def handle_ask(args: argparse.Namespace) -> int:
    """Perform RAG question answering against a PDF document."""
    path = Path(args.pdf_path)
    if not path.exists():
        print(f"Error: File '{args.pdf_path}' does not exist.", file=sys.stderr)
        return 1
    pages = parse_pdf(str(path))
    if not pages:
        print("Error: Document has no extractable text.", file=sys.stderr)
        return 1

    temp_session = f"cli_{uuid.uuid4().hex[:8]}"
    try:
        chunks = chunk_document(pages)
        embed_and_store(chunks, temp_session)
        relevant_chunks = retrieve(args.query, temp_session, top_k=args.top_k)
        answer = chat_with_document(args.query, relevant_chunks)
        print("\n" + answer + "\n")
    finally:
        delete_session(temp_session)
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Construct top-level argument parser for lumen command."""
    parser = argparse.ArgumentParser(
        prog="lumen",
        description="Lumen - Document Intelligence CLI",
    )
    subparsers = parser.add_subparsers(dest="subcommand", help="Available subcommands")

    parse_p = subparsers.add_parser("parse", help="Extract text from a PDF document")
    parse_p.add_argument("pdf_path", help="Path to PDF file")
    parse_p.add_argument(
        "--preview-chars",
        type=int,
        default=200,
        help="Max characters to preview per page",
    )
    parse_p.set_defaults(handler=handle_parse)

    summ_p = subparsers.add_parser("summarize", help="Generate structured document summary")
    summ_p.add_argument("pdf_path", help="Path to PDF file")
    summ_p.set_defaults(handler=handle_summarize)

    ask_p = subparsers.add_parser("ask", help="Query document using conversational RAG")
    ask_p.add_argument("pdf_path", help="Path to PDF file")
    ask_p.add_argument("-q", "--query", required=True, help="Question to ask")
    ask_p.add_argument("--top-k", type=int, default=5, help="Number of chunks to retrieve")
    ask_p.set_defaults(handler=handle_ask)

    diag_p = subparsers.add_parser("verify-env", help="Check dependencies and API keys")

    def handle_diag(args):
        from scripts.verify_env import check_environment

        return 0 if check_environment() else 1

    diag_p.set_defaults(handler=handle_diag)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Main CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.subcommand:
        parser.print_help()
        return 0
    return args.handler(args)


if __name__ == "__main__":
    sys.exit(main())
