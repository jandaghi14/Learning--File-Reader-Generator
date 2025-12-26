# File Reader Generator

Day 61 project - Learning generators in Python.

## Features
- `line_reader()` - Read file line by line (memory efficient)
- `filtered_reader()` - Only lines containing keyword
- `numbered_reader()` - Lines with line numbers

## Usage
```python
for line_num, line in numbered_reader('test.txt'):
    print(f"{line_num}: {line}")
```

## What I Learned
- Generators use `yield` instead of `return`
- Memory efficient for large files
- `for` loop calls `next()` automatically