#!/usr/bin/env python3
"""
nlrename: CLI tool to rename files using natural language expressions.

Supported expressions:
  - "today's date + original name" -> "2026-05-31_original_name.txt"
  - "sequential number + original name" -> "001_original_name.txt"
  - "regex(s/foo/bar/)" -> replaces "foo" with "bar" in filename
  - "lowercase" -> converts filename to lowercase
  - "uppercase" -> converts filename to uppercase

Usage:
  nlrename "today's date + original name" file1.txt file2.txt
  nlrename "sequential number + original name" *.txt
  nlrename "regex(s/foo/bar/)" file.txt
"""

import os
import re
from datetime import datetime
from pathlib import Path
import click
from dateutil.relativedelta import relativedelta


@click.command()
@click.argument("expression", type=str)
@click.argument("files", type=click.Path(exists=True), nargs=-1)
def cli(expression: str, files: tuple) -> None:
    """Rename files using natural language expressions."""
    if not files:
        raise click.UsageError("No files provided.")
    
    for idx, file_path in enumerate(files, start=1):
        try:
            new_name = transform_filename(expression, file_path, idx)
            rename_file(file_path, new_name)
        except Exception as e:
            click.echo(f"❌ {file_path}: {e}", err=True)


def transform_filename(expression: str, file_path: str, idx: int) -> str:
    """Apply the expression to the filename."""
    path = Path(file_path)
    dirname = path.parent
    stem = path.stem
    suffix = path.suffix
    
    # Apply the expression
    new_stem = stem
    
    # Case transformations
    if expression.lower() == "lowercase":
        new_stem = stem.lower()
    elif expression.lower() == "uppercase":
        new_stem = stem.upper()
    
    # Date + original name
    elif "today's date" in expression.lower():
        today = datetime.now().strftime("%Y-%m-%d")
        new_stem = f"{today}_{stem}"
    
    # Sequential number + original name
    elif "sequential number" in expression.lower():
        new_stem = f"{idx:03d}_{stem}"
    
    # Regex substitution
    elif expression.lower().startswith("regex("):
        match = re.match(r"regex\(s/(.*?)/(.*?)/\)", expression, re.IGNORECASE)
        if not match:
            raise ValueError("Invalid regex expression. Use: regex(s/foo/bar/)")
        old, new = match.groups()
        new_stem = re.sub(old, new, stem)
    
    else:
        raise ValueError(f"Unsupported expression: {expression}")
    
    return f"{new_stem}{suffix}"


def rename_file(old_path: str, new_name: str) -> None:
    """Rename a file, handling duplicates."""
    old_path = Path(old_path)
    new_path = old_path.with_name(new_name)
    
    if old_path == new_path:
        return
    
    if new_path.exists():
        raise FileExistsError(f"Target file exists: {new_path}")
    
    old_path.rename(new_path)
    click.echo(f"✅ {old_path} -> {new_path}")


if __name__ == "__main__":
    cli()