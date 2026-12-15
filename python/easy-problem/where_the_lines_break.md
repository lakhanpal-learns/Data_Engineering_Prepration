# Where the Lines Break

**Difficulty:** Easy  
**Topic:** String manipulation, `split()`  
**Asked by:** Access-log parsing

## Problem

Access-log lines may contain uneven whitespace, including extra spaces at the beginning, end, or between fields.

Write a function `tokenize(line)` that splits the line into its whitespace-separated fields. Ignore empty fields. If the line contains only whitespace, return an empty list.

### Example 1

**Input**
```python
line = "GET /home 200"
```

**Output**
```python
["GET", "/home", "200"]
```

### Example 2: Uneven whitespace

**Input**
```python
line = "  GET    /home   200  "
```

**Output**
```python
["GET", "/home", "200"]
```

### Example 3: Whitespace only

**Input**
```python
line = "     "
```

**Output**
```python
[]
```

## Solution

```python
def tokenize(line: str) -> list:
    return line.split()
```

## Explanation

- `line.split()` splits the string wherever whitespace occurs.
- With no argument, `split()` treats consecutive whitespace as one separator.
- It automatically ignores leading and trailing whitespace.
- If the string contains only whitespace, it returns an empty list.

## Important distinction

```python
"  Python     SQL   ".split()
# ["Python", "SQL"]

"  Python     SQL   ".split(" ")
# ['', '', 'Python', '', '', '', 'SQL', '', '', '']
```

Use `split()` when the input may contain irregular whitespace. Use `split(" ")` only when you specifically need to split on literal single-space characters and preserve empty fields.

## Complexity

Let `n` be the number of characters in the input line.

- **Time:** O(n), because the string is scanned to identify tokens.
- **Space:** O(n) in the worst case for the resulting list of tokens.

## Key takeaway

For whitespace-separated text with unpredictable spacing, `line.split()` is usually the simplest and correct approach.
