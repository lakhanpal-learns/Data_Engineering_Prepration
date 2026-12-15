# The Address Surgeon

**Company:** Lob

## Problem

Write `parse_address(address)` to parse a US mailing address stored in one string and return a dictionary with four fields:

- `street`
- `city`
- `state`
- `zip`

Example input:

```python
"123 Main St, Springfield, IL 62704"
```

Expected output:

```python
{
    "street": "123 Main St",
    "city": "Springfield",
    "state": "IL",
    "zip": "62704"
}
```

## Solution

```python
def parse_address(address):
    parts = address.split(",")

    street = parts[0].strip()
    city = parts[1].strip()

    state_zip = parts[2].strip().split()

    state = state_zip[0]
    zip_code = state_zip[1]

    return {
        "street": street,
        "city": city,
        "state": state,
        "zip": zip_code
    }
```

## How it works

1. `address.split(",")` separates the address into three parts: street, city, and the state/ZIP section.
2. `.strip()` removes whitespace from the beginning and end of a string.
3. `parts[2].strip().split()` separates the state and ZIP using whitespace.
4. List indexes start at zero, so `state_zip[0]` is the state and `state_zip[1]` is the ZIP code.
5. The function returns the four values in a dictionary.

### Important string methods

| Method | What it does |
|---|---|
| `.split(",")` | Splits a string wherever a comma occurs |
| `.split(" ")` | Splits a string wherever a regular space occurs |
| `.split()` | Splits on whitespace and handles repeated spaces or tabs |
| `.strip()` | Removes whitespace from both ends |

Prefer `.split()` without an argument when splitting words or fields on arbitrary whitespace.

## Dry run

Input:

```python
address = "123 Main St, Springfield, IL 62704"
```

After splitting by commas:

```python
["123 Main St", " Springfield", " IL 62704"]
```

After stripping and splitting the final part:

```python
street = "123 Main St"
city = "Springfield"
state_zip = ["IL", "62704"]
state = "IL"
zip_code = "62704"
```

The returned dictionary is:

```python
{
    "street": "123 Main St",
    "city": "Springfield",
    "state": "IL",
    "zip": "62704"
}
```

## Complexity

Let **n** be the number of characters in the address.

- **Time:** O(n) — splitting and trimming process the input string.
- **Space:** O(n) — the split parts and returned dictionary store data derived from the input.

## Revision takeaway

For a structured string with comma-separated sections, split on commas first. Trim each section with `.strip()`. If one section contains multiple whitespace-separated values, use `.split()` and access the resulting list by index.

**Remember:** `strip()` removes whitespace only at the edges; it does not remove spaces between words.
