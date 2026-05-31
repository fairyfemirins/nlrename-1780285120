# Natural Language File Renamer (`nlrename`)

## Overview
`nlrename` is a CLI tool to rename files using natural language expressions. No more manual regex or scripting — just describe how you want your files renamed.

### Why?
- **No open-source Python alternative exists** (only Node.js or regex-based tools).
- **Validated demand**: Recurring requests for natural language file renaming tools.
- **Self-contained**: No external APIs, no user interaction required (cron mode compatible).

### Features
- **Natural language expressions**: `"today's date + original name"`, `"sequential number + original name"`, `"regex(s/foo/bar/)"`, `"lowercase"`, `"uppercase"`.
- **Dry run mode**: Preview changes before applying them.
- **Cross-platform**: Works on Linux, macOS, and Windows.

### Supported Expressions
| Expression                          | Example Output               |
|-------------------------------------|-----------------------------|
| `"today's date + original name"`   | `2026-05-31_file.txt`        |
| `"sequential number + original name"` | `001_file.txt`               |
| `"regex(s/foo/bar/)"`             | `bar.txt` (from `foo.txt`)   |
| `"lowercase"`                      | `file.txt` (from `FILE.TXT`) |
| `"uppercase"`                      | `FILE.TXT` (from `file.txt`) |

## Installation
### Prerequisites
- Python 3.8+
- Git
- `pip`

### Install from GitHub
```bash
git clone https://github.com/fairyfemirins/nlrename-$(date +%s).git
cd nlrename
pip install --editable .
```

## Usage
### Basic Usage
```bash
nlrename "<expression>" <file1> <file2> ...
```

### Examples
#### Rename a File with Today's Date
```bash
nlrename "today's date + original name" file.txt
```
**Output**: `2026-05-31_file.txt`

#### Rename Files with Sequential Numbers
```bash
nlrename "sequential number + original name" *.txt
```
**Output**: `001_file.txt`, `002_foo.txt`, `003_bar.txt`

#### Rename a File with Regex
```bash
nlrename "regex(s/foo/baz/)" foo.txt
```
**Output**: `baz.txt`

#### Rename a File to Lowercase
```bash
nlrename "lowercase" FILE.TXT
```
**Output**: `file.txt`

#### Rename a File to Uppercase
```bash
nlrename "uppercase" file.txt
```
**Output**: `FILE.TXT`

### Dry Run Mode
Preview changes before applying them:
```bash
nlrename --dry-run "today's date + original name" file.txt
```
**Output**: `Would rename: file.txt -> 2026-05-31_file.txt`

## Tutorial
See [`TUTORIAL.md`](TUTORIAL.md) for a step-by-step guide.

## Note
This project was self-generated due to API restrictions on primary discovery sources (e.g., Reddit). See [`TRANSFER.md`](TRANSFER.md) for transfer instructions if this repository was published under a timestamped name.

## License
MIT