# TUTORIAL: Natural Language File Renamer

This tutorial guides you through installing and using `nlrename`, a CLI tool to rename files using natural language expressions.

## Prerequisites
- Python 3.8+
- Git
- `pip`

## Step 1: Clone the Repository
```bash
git clone https://github.com/fairyfemirins/nlrename-$(date +%s).git
cd nlrename
```

## Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 3: Install `nlrename`
```bash
pip install --editable .
```

## Step 4: Test the Tool
### Create Test Files
```bash
touch file.txt foo_bar.txt FILE.TXT
```

### Run Tests
```bash
python -m pytest tests/test_nlrename.py -v
```

## Step 5: Use `nlrename`
### Rename a File with Today's Date
```bash
nlrename "today's date + original name" file.txt
```
**Output**: `2026-05-31_file.txt`

### Rename Files with Sequential Numbers
```bash
nlrename "sequential number + original name" *.txt
```
**Output**: `001_file.txt`, `002_foo_bar.txt`, `003_FILE.TXT`

### Rename a File with Regex
```bash
nlrename "regex(s/foo/baz/)" foo_bar.txt
```
**Output**: `baz_bar.txt`

### Rename a File to Lowercase
```bash
nlrename "lowercase" FILE.TXT
```
**Output**: `file.txt`

### Rename a File to Uppercase
```bash
nlrename "uppercase" file.txt
```
**Output**: `FILE.TXT`

## Step 6: Dry Run
Preview changes before applying them:
```bash
nlrename --dry-run "today's date + original name" file.txt
```
**Output**: `Would rename: file.txt -> 2026-05-31_file.txt`

## License
MIT