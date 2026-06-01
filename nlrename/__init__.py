#!/usr/bin/env python3
"""
nlrename: Rename files using natural language expressions.

Examples:
  nlrename "today's date + original name" *.txt
  nlrename "sequential number + original name" *.jpg
  nlrename "regex(s/foo/bar/)" *.md
  nlrename "lowercase" *
  nlrename "uppercase" *
"""

import os
import re
import sys
from datetime import datetime
from typing import List, Optional

import click
from dateutil.parser import parse as dateutil_parse


def parse_expression(expression: str, index: int = 0, name: str = "") -> str:
    """Parse natural language expression into a filename pattern."""
    expression = expression.strip()
    
    # Date expressions (e.g., "today's date")
    if "today's date" in expression:
        today = datetime.now().strftime("%Y-%m-%d")
        expression = expression.replace("today's date", today)
    
    # Sequential number (e.g., "sequential number")
    if "sequential number" in expression:
        expression = expression.replace("sequential number", f"{index:03d}")
    
    # Regex (e.g., "regex(s/foo/bar/)")
    regex_match = re.search(r'regex\(s/(.*?)/(.*?)/\)', expression)
    if regex_match:
        pattern, repl = regex_match.groups()
        expression = re.sub(pattern, repl, expression)
    
    # Case transformations
    if expression == "lowercase":
        return name.lower()
    elif expression == "uppercase":
        return name.upper()
    
    return expression


def rename_file(original_path: str, expression: str, index: int = 0) -> Optional[str]:
    """Rename a single file using the parsed expression."""
    dirname, basename = os.path.split(original_path)
    name, ext = os.path.splitext(basename)
    
    # Parse expression
    parsed = parse_expression(expression, index, name)
    if parsed != expression:  # Only replace if expression was transformed
        new_name = parsed.replace("original name", name) + ext
    else:
        new_name = parsed + ext
    
    new_path = os.path.join(dirname, new_name)
    if new_path != original_path:
        os.rename(original_path, new_path)
        return new_path
    return None


@click.command()
@click.argument('expression', type=str)
@click.argument('files', type=click.Path(exists=True), nargs=-1)
def cli(expression: str, files: List[str]) -> None:
    """Rename files using natural language expressions."""
    if not files:
        click.echo("Error: No files provided.", err=True)
        sys.exit(1)
    
    for idx, file_path in enumerate(files, start=1):
        try:
            new_path = rename_file(file_path, expression, idx)
            if new_path:
                click.echo(f"Renamed: {file_path} -> {new_path}")
        except Exception as e:
            click.echo(f"Error renaming {file_path}: {e}", err=True)


if __name__ == "__main__":
    cli()