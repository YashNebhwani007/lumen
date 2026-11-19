"""
Maintenance script to clean expired ChromaDB collections and uploaded PDFs.
"""

import argparse
import os
import shutil
import time
from pathlib import Path

DEFAULT_CHROMA_DIR = Path("chroma_db")
DEFAULT_UPLOAD_DIR = Path("uploads")


def clean_storage(
    max_age_hours: float = 24.0,
    chroma_dir: Path = DEFAULT_CHROMA_DIR,
    upload_dir: Path = DEFAULT_UPLOAD_DIR,
    purge_all: bool = False,
) -> dict[str, int]:
    """
    Remove temporary upload files and vector collections.

    Returns dict with counts of removed files and folders.
    """
    now = time.time()
    cutoff = now - (max_age_hours * 3600)
    removed_files = 0
    removed_dirs = 0

    if upload_dir.exists():
        for item in upload_dir.iterdir():
            if purge_all or item.stat().st_mtime < cutoff:
                if item.is_file():
                    item.unlink()
                    removed_files += 1
                elif item.is_dir():
                    shutil.rmtree(item)
                    removed_dirs += 1

    if purge_all and chroma_dir.exists():
        for item in chroma_dir.iterdir():
            if item.is_file():
                item.unlink()
                removed_files += 1
            elif item.is_dir():
                shutil.rmtree(item)
                removed_dirs += 1

    return {"removed_files": removed_files, "removed_dirs": removed_dirs}


def main() -> None:
    parser = argparse.ArgumentParser(description="Purge temporary files and vector cache.")
    parser.add_argument("--hours", type=float, default=24.0, help="Max file age in hours")
    parser.add_argument("--all", action="store_true", help="Purge all cache without age filter")
    args = parser.parse_args()

    results = clean_storage(max_age_hours=args.hours, purge_all=args.all)
    print(f"Cleaned {results['removed_files']} files and {results['removed_dirs']} directories.")


if __name__ == "__main__":
    main()
