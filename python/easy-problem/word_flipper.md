# The Word Flipper

## Problem

Given a string `sentence` containing words separated by single spaces, return the same sentence with the order of the words reversed.

### Examples

**Example 1**

Input:
```python
sentence = "hello world"
```

Output:
```text
"world hello"
```

**Example 2**

Input:
```python
sentence = "the quick brown fox"
```

Output:
```text
"fox brown quick the"
```

## Solution

```python
def word_flipper(sentence):
    words = sentence.split()
    words.reverse()
    return " ".join(words)
```

## Explanation

1. `sentence.split()` converts the sentence into a list of words.
2. `words.reverse()` reverses the order of words in that list. It changes the list in place.
3. `" ".join(words)` joins the reversed words into one string, placing a single space between them.
4. `return` sends the final string back.

## Dry Run

Input:

```python
sentence = "the quick brown fox"
```

| Step | Operation | Result |
|---|---|---|
| 1 | `words = sentence.split()` | `['the', 'quick', 'brown', 'fox']` |
| 2 | `words.reverse()` | `['fox', 'brown', 'quick', 'the']` |
| 3 | `" ".join(words)` | `"fox brown quick the"` |

Output:

```text
fox brown quick the
```

## Complexity

Let **n** be the number of characters in the input sentence.

- **Time Complexity:** `O(n)` — splitting, reversing the words, and joining take linear time overall.
- **Space Complexity:** `O(n)` — the list of words and the resulting string require additional space.

## Revision Takeaway

- `split()`: string → list of words.
- `reverse()`: reverses a list in place.
- `" ".join(words)`: list of words → string.
- The task reverses the **word order**, not the characters inside each word.
