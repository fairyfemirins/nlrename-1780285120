# nlrename Tutorial

Reproducible guide to using `nlrename`.

## Setup
```bash
cd /tmp
mkdir nlrename-demo && cd nlrename-demo
pip install git+https://github.com/femirins/nlrename.git
```

## Test Files
```bash
echo "Hello" > test1.txt
echo "World" > test2.txt
touch "UPPERCASE.TXT" "lowercase.txt"
```

## Examples

### 1. Date Expressions
```bash
nlrename "today's date + original name" *.txt
```
**Output:**
```
Renamed: test1.txt -> 2026-06-01_test1.txt
Renamed: test2.txt -> 2026-06-01_test2.txt
```

### 2. Sequential Numbering
```bash
nlrename "sequential number + original name" *.txt
```
**Output:**
```
Renamed: 2026-06-01_test1.txt -> 001_2026-06-01_test1.txt
Renamed: 2026-06-01_test2.txt -> 002_2026-06-01_test2.txt
```

### 3. Regex Transformations
```bash
nlrename "regex(s/2026-06-01/date/)" *.txt
```
**Output:**
```
Renamed: 001_2026-06-01_test1.txt -> 001_date_test1.txt
Renamed: 002_2026-06-01_test2.txt -> 002_date_test2.txt
```

### 4. Case Transformations
```bash
nlrename "lowercase" *
```
**Output:**
```
Renamed: UPPERCASE.TXT -> uppercase.txt
```

```bash
nlrename "uppercase" *.txt
```
**Output:**
```
Renamed: lowercase.txt -> LOWERCASE.TXT
```