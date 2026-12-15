# The First Encounter

**Company:** Nintendo

## Problem

Given a string `s`, return a dictionary that maps each distinct character to the index where it first appears.

### Examples

```python
s = "hello"
# Output: {'h': 0, 'e': 1, 'l': 2, 'o': 4}

s = "abc"
# Output: {'a': 0, 'b': 1, 'c': 2}
```

## Approach: Use a dictionary

We need to remember two things for every character: the character itself and the index where it appeared for the first time.

A Python dictionary stores key-value pairs. We use the character as the key and its first index as the value.

## Solution

```python
def first_encounter(s):
    result = {}

    for i, char in enumerate(s):
        if char not in result:
            result[char] = i

    return result


print(first_encounter("hello"))
print(first_encounter("abc"))
```

### Output

```python
{'h': 0, 'e': 1, 'l': 2, 'o': 4}
{'a': 0, 'b': 1, 'c': 2}
```

## How the solution works

1. `result = {}` creates an empty dictionary.
2. `enumerate(s)` gives both the index (`i`) and the character (`char`) while traversing the string.
3. `if char not in result:` checks whether this character has not been stored before.
4. `result[char] = i` stores the character and its current index only on its first appearance.
5. `return result` returns the completed dictionary.

We do not need to increment `i` manually. The `for` loop advances to the next character automatically.

## Dry run

Input: `s = "hello"`

| Index (`i`) | Character | Already in `result`? | Action | Dictionary after step |
|---:|:---:|:---:|---|---|
| 0 | h | No | Store `h: 0` | `{'h': 0}` |
| 1 | e | No | Store `e: 1` | `{'h': 0, 'e': 1}` |
| 2 | l | No | Store `l: 2` | `{'h': 0, 'e': 1, 'l': 2}` |
| 3 | l | Yes | Skip; keep first index | `{'h': 0, 'e': 1, 'l': 2}` |
| 4 | o | No | Store `o: 4` | `{'h': 0, 'e': 1, 'l': 2, 'o': 4}` |

Final result:

```python
{'h': 0, 'e': 1, 'l': 2, 'o': 4}
```

The second `l` is skipped because the dictionary already contains `l` with its first index, `2`.

## Complexity analysis

Let `n` be the length of the input string and `k` be the number of distinct characters.

- **Time: O(n)** — we traverse the string once. Dictionary membership checks and insertions take O(1) average time.
- **Space: O(k)** — the dictionary stores one entry per distinct character.

## Revision takeaway

Remember this dictionary pattern:

```python
if item not in dictionary:
    dictionary[item] = value
```

Use it when a problem asks you to preserve the first occurrence of an item.
