# Natural Language File Renamer (nlrename)

A CLI tool to rename files using natural language expressions. Supports:
- Date-based renaming (e.g., `"today's date + original name"`).
- Sequential numbering (e.g., `"sequential number + original name"`).
- Regex transformations (e.g., `"regex(s/foo/bar/)"`).
- Case transformations (e.g., `"lowercase"`, `"uppercase"`).

## Note
This project was self-generated due to API restrictions on primary discovery sources (e.g., Reddit).

## Installation
```bash
pip install nlrename
```

## Usage
```bash
nlrename "today's date + original name" file.txt
nlrename "sequential number + original name" *.jpg
nlrename "regex(s/foo/bar/)" file.txt
nlrename "lowercase" FILE.TXT
```

## Examples
```bash
# Rename file.txt to 2026-05-31_file.txt
nlrename "today's date + original name" file.txt

# Rename files to 1_file.jpg, 2_file.jpg, etc.
nlrename "sequential number + original name" *.jpg

# Replace 'foo' with 'bar' in filename
nlrename "regex(s/foo/bar/)" file.txt

# Convert filename to lowercase
nlrename "lowercase" FILE.TXT
```

## Technical Architecture
- **CLI Framework**: `click` (for argument parsing and help text).
- **Date Parsing**: `python-dateutil` (for natural language date expressions).
- **Regex**: Python `re` module (for pattern matching and substitution).
- **File Operations**: Python `os` and `shutil` (for safe file renaming).

## License
MIT# Transfer Instructions

This repository was published under `fairyfemirins/nlrename-1780267119` due to namespace restrictions in cron mode.

To transfer to `Femirins/nlrename`:
1. Go to: [Repository Settings](https://github.com/fairyfemirins/nlrename-1780267119/settings)
2. Under "Danger Zone", select "Transfer repository".
3. Enter `Femirins/nlrename` as the new owner.