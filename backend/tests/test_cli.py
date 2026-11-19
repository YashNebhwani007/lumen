"""
Unit tests for the Lumen CLI command parser and subcommands.
"""

import pytest
from backend.app.cli import build_parser, main


def test_cli_help_flag(capsys) -> None:
    """Verify lumen --help prints usage without error."""
    parser = build_parser()
    with pytest.raises(SystemExit) as exc_info:
        parser.parse_args(["--help"])
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "Lumen - Document Intelligence CLI" in captured.out


def test_cli_no_args_prints_help(capsys) -> None:
    """Verify running lumen with no arguments exits cleanly."""
    exit_code = main([])
    assert exit_code == 0
    captured = capsys.readouterr()
    assert "usage:" in captured.out


def test_cli_parse_subcommand(sample_pdf_path, capsys) -> None:
    """Verify lumen parse extracts pages and prints to stdout."""
    exit_code = main(["parse", str(sample_pdf_path)])
    assert exit_code == 0
    captured = capsys.readouterr()
    assert "Extracted 2 pages" in captured.out
    assert "Page 1" in captured.out
