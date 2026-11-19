"""
Unit tests for administrative maintenance scripts.
"""

from pathlib import Path

from scripts.clean_cache import clean_storage


def test_clean_storage(tmp_path: Path) -> None:
    """Verify clean_storage purges old files from upload directory."""
    test_upload = tmp_path / "uploads"
    test_upload.mkdir()
    test_file = test_upload / "old_doc.pdf"
    test_file.write_text("dummy", encoding="utf-8")

    result = clean_storage(
        max_age_hours=0.0,
        upload_dir=test_upload,
        purge_all=True,
    )
    assert result["removed_files"] == 1
    assert not test_file.exists()


def test_verify_env_check() -> None:
    """Verify check_environment executes and returns a boolean status."""
    from scripts.verify_env import check_environment

    result = check_environment()
    assert isinstance(result, bool)
