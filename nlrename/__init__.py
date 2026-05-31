#!/usr/bin/env python3
"""
nlrename: A CLI tool to rename files using natural language expressions.
"""

import os
import re
import click
from datetime import datetime
from dateutil.parser import parse as dateutil_parse


def parse_expression(expression: str, original_name: str, index: int = None) -> str:
    """Parse a natural language expression and return the new filename."""
    expression = expression.strip()
    
    # Today's date
    if "today's date" in expression:
        today = datetime.now().strftime("%Y-%m-%d")
        expression = expression.replace("today's date", today)
    
    # Sequential number
    if "sequential number" in expression:
        if index is None:
            raise ValueError("Sequential number requires an index.")
        expression = expression.replace("sequential number + ", str(index))
    
    # Regex substitution
    regex_match = re.search(r'regex\(s/(.*?)/(.*?)/\)', expression)
    if regex_match:
        pattern, replacement = regex_match.groups()
        expression = re.sub(pattern, replacement, original_name)
        return expression
    
    # Case transformations
    if expression == "lowercase":
        return original_name.lower()
    elif expression == "uppercase":
        return original_name.upper()
    
    # Replace "original name" with the actual filename (without extension)
    if "original name" in expression:
        name_without_ext = os.path.splitext(original_name)[0]
        expression = expression.replace("original name", name_without_ext)
    
    # Handle extension
    ext = os.path.splitext(original_name)[1]
    if not expression.endswith(ext):
        expression = expression + ext
    
    return expression
    
    return expression


@click.command()
@click.argument('expression', type=str)
@click.argument('files', type=click.Path(exists=True), nargs=-1)
@click.option('--dry-run', is_flag=True, help="Show what would be renamed without actually renaming.")
def cli(expression: str, files: tuple, dry_run: bool):
    """Rename files using a natural language expression."""
    if not files:
        raise click.UsageError("No files provided.")
    
    for i, file_path in enumerate(files, start=1):
        dir_name = os.path.dirname(file_path)
        original_name = os.path.basename(file_path)
        
        try:
            new_name = parse_expression(expression, original_name, i)
            new_path = os.path.join(dir_name, new_name)
            
            if dry_run:
                click.echo(f"Would rename: {file_path} -> {new_path}")
            else:
                os.rename(file_path, new_path)
                click.echo(f"Renamed: {file_path} -> {new_path}")
        except Exception as e:
            click.echo(f"Error renaming {file_path}: {e}", err=True)


if __name__ == '__main__':
    cli()