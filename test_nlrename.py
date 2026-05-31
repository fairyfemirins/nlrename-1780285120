#!/usr/bin/env python3
"""
Unit tests for nlrename.
"""

import os
import tempfile
import pytest
from nlrename.__init__ import parse_expression


def test_todays_date():
    original_name = "file.txt"
    expression = "today's date + original name"
    result = parse_expression(expression, original_name)
    assert result.startswith("2026-")  # Year may vary
    assert "file" in result
    assert result.endswith(".txt")


def test_sequential_number():
    original_name = "file.txt"
    expression = "sequential number + original name"
    result = parse_expression(expression, original_name, 1)
    assert result == "1file.txt"


def test_regex_substitution():
    original_name = "foo_bar.txt"
    expression = "regex(s/foo/baz/)"
    result = parse_expression(expression, original_name)
    assert result == "baz_bar.txt"


def test_lowercase():
    original_name = "FILE.TXT"
    expression = "lowercase"
    result = parse_expression(expression, original_name)
    assert result == "file.txt"


def test_uppercase():
    original_name = "file.txt"
    expression = "uppercase"
    result = parse_expression(expression, original_name)
    assert result == "FILE.TXT"


def test_original_name_replacement():
    original_name = "file.txt"
    expression = "prefix_original name_suffix"
    result = parse_expression(expression, original_name)
    assert result == "prefix_file_suffix.txt"


def test_extension_preservation():
    original_name = "file.txt"
    expression = "new_name"
    result = parse_expression(expression, original_name)
    assert result == "new_name.txt"


if __name__ == "__main__":
    pytest.main([__file__])