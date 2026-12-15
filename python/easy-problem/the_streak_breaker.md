# The Streak Breaker

**Company:** Take-Two Interactive  
**Difficulty:** Easy (our learning classification)  
**Topic:** Lists, iteration, consecutive duplicates

## Problem

Given a list of sensor readings, remove repeated values only when they appear consecutively. Keep the first value from each consecutive run and return the compacted values as a new list.

### Example

**Input**
```python
items = [1, 1, 2, 3, 3, 3, 2]
```

**Output**
```python
[1, 2, 3, 2]
```

The final `2` remains because it is not adjacent to the earlier `2`. This problem does not ask us to remove all duplicate values globally.

## Solution

```python
def remove_consecutive_dupes(items):
    result = []

    for value in items:
        if not result or value != result[-1]:
            result.append(value)

    return result
```

## Explanation

1. `result = []` creates a new list for the compacted output.
2. `for value in items` visits each input value in order.
3. `not result` checks whether the output list is still empty. This safely handles an empty input list.
4. `result[-1]` gets the last value already added to the output.
5. If the current value differs from the last output value, append it. Otherwise, skip it.
6. Return the new list.

## Dry Run

Input: `[1, 1, 2, 3, 3, 3, 2]`

| Current value | Last value in result | Action | Result |
|---:|---:|---|---|
| 1 | Empty | Append | `[1]` |
| 1 | 1 | Skip | `[1]` |
| 2 | 1 | Append | `[1, 2]` |
| 3 | 2 | Append | `[1, 2, 3]` |
| 3 | 3 | Skip | `[1, 2, 3]` |
| 3 | 3 | Skip | `[1, 2, 3]` |
| 2 | 3 | Append | `[1, 2, 3, 2]` |

Final output: `[1, 2, 3, 2]`

## Edge Cases

```python
remove_consecutive_dupes([])          # []
remove_consecutive_dupes([5])         # [5]
remove_consecutive_dupes([2, 2, 2])    # [2]
remove_consecutive_dupes([1, 2, 1])    # [1, 2, 1]
```

## Complexity

Let `n` be the number of elements in `items`.

- **Time:** O(n) — each input element is visited once; list append is amortized O(1).
- **Auxiliary space:** O(n) in the worst case for the new result list.

## Important Python Concepts

- `result[-1]`: accesses the last element of a list.
- `not result`: checks whether a list is empty.
- `!=`: checks whether two values are different.
- `append()`: adds one value to the end of a list.

## Key Takeaway

To remove only consecutive duplicates, compare each item with the last item kept in the output. Do not use a set: a set would remove duplicates even when they occur in separate positions.
