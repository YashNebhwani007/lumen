"""
Diagnostic utility to verify local Python environment, packages, and API keys.
"""

import os
import sys


def check_environment() -> bool:
    """Validate python runtime and core dependencies."""
    print("=== Lumen Environment Diagnostics ===")
    print(f"Python Version: {sys.version.split()[0]}")

    all_passed = True
    required_modules = [
        "fitz",
        "chromadb",
        "langchain_text_splitters",
        "fastapi",
        "groq",
        "aiofiles",
    ]

    for mod in required_modules:
        try:
            __import__(mod)
            print(f"  [OK] {mod}")
        except ImportError:
            print(f"  [FAIL] {mod} is missing")
            all_passed = False

    groq_key = os.getenv("GROQ_API_KEY")
    if groq_key:
        print(f"  [OK] GROQ_API_KEY is configured ({groq_key[:6]}...)")
    else:
        print("  [WARN] GROQ_API_KEY is not set in environment or .env file.")

    return all_passed


def main() -> None:
    ok = check_environment()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
