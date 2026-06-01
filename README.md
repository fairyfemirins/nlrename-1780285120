# nlrename: Natural Language File Renamer

Rename files using natural language expressions. No regex required.

## Features
- **Date Expressions**: `"today's date + original name"` → `2026-06-01_test.txt`
- **Sequential Numbering**: `"sequential number + original name"` → `001_test.txt`
- **Regex Transformations**: `"regex(s/foo/bar/)"` → `bar.txt`
- **Case Transformations**: `"lowercase"` → `test.txt`, `"uppercase"` → `TEST.TXT`

## Installation
```bash
pip install git+https://github.com/femirins/nlrename.git
```

## Usage
```bash
nlrename "today's date + original name" *.txt
nlrename "sequential number + original name" *.jpg
nlrename "regex(s/foo/bar/)" *.md
nlrename "lowercase" *
```

## Tutorial
See [TUTORIAL.md](TUTORIAL.md) for reproducible examples.

## Note
This project was self-generated due to API restrictions on primary discovery sources (e.g., Reddit). See [TRANSFER.md](TRANSFER.md) for transfer instructions.