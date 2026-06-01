#!/usr/bin/env python3
"""Tests for nlrename."""

import os
import tempfile
from pathlib import Path

import pytest
from nlrename import parse_expression


def test_parse_expression_todays_date():
    original_name = "file"
    result = parse_expression("today's date + original name", original_name)
    assert result.startswith("202")  # Year prefix
    assert "file" in result


def test_parse_expression_sequential():
    original_name = "file"
    result = parse_expression("sequential number + original name", original_name, 1)
    assert result == "001file"


def test_parse_expression_regex():
    original_name = "file_foo"
    result = parse_expression("regex(s/foo/bar/)", original_name)
    assert result == "file_bar"


def test_parse_expression_lowercase():
    original_name = "FILE"
    result = parse_expression("lowercase", original_name)
    assert result == "file"


def test_parse_expression_uppercase():
    original_name = "file"
    result = parse_expression("uppercase", original_name)
    assert result == "FILE"


def test_cli_dry_run():
    with tempfile.TemporaryDirectory() as tmpdir:
        test_file = Path(tmpdir) / "test.txt"
        test_file.touch()
        
        # Import here to avoid side effects
        from nlrename import cli
        
        # Simulate CLI call
        cli(["today's date + original name", str(test_file), "--dry-run"])
        assert test_file.exists()  # File should not be renamed in dry-run


if __name__ == "__main__":
    pytest.main(["-v"])