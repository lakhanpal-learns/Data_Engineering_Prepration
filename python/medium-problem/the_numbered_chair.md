# The Numbered Chair

## Problem

Given a dictionary `data` mapping player names to scores, return the player name at position `n` when players are ranked by:

1. Score in descending order (highest score first).
2. Player name in ascending alphabetical order when scores are tied.

The position `n` is 1-based. Return `None` if `n` is less than 1 or greater than the number of players.

## Example

Input:

```python
n = 2
data = {"a": 1, "b": 2, "c": 100, "d": 30}
```

Output:

```python
"d"
```

## Solution

```python
def nth_highest_key(n: int, data: dict[str, int]) -> str | None:
    sorted_scores = sorted(
        data.items(),
        key=lambda item: (-item[1], item[0])
    )

    if n < 1 or n > len(sorted_scores):
        return None

    return sorted_scores[n - 1][0]
```

## Explanation

1. `data.items()` produces pairs in the form `(player_name, score)`.
2. `sorted()` sorts those pairs using the key returned by the lambda.
3. `lambda item: (-item[1], item[0])` returns a tuple containing two sorting criteria:
   - `-item[1]`: negative score. Normal ascending sorting therefore puts higher scores first.
   - `item[0]`: player name. If scores are equal, names are compared alphabetically in ascending order.
4. Python compares tuples from left to right. It compares the second element only when the first elements are equal.
5. The range check returns `None` for an invalid 1-based position.
6. `sorted_scores[n - 1]` selects the requested position because Python list indexes start at zero.
7. `[0]` extracts the player name from the selected `(name, score)` pair.

## Dry Run

Input:

```python
n = 2
data = {
    "Rahul": 70,
    "Aman": 90,
    "Karan": 80
}
```

The lambda creates these sort keys:

| Item | Sort key |
|---|---|
| `("Rahul", 70)` | `(-70, "Rahul")` |
| `("Aman", 90)` | `(-90, "Aman")` |
| `("Karan", 80)` | `(-80, "Karan")` |

After sorting:

```python
[
    ("Aman", 90),
    ("Karan", 80),
    ("Rahul", 70)
]
```

Since `n = 2`, the Python index is `n - 1 = 1`.

```python
sorted_scores[1][0]
# "Karan"
```

## Tie-Breaking Example

Input:

```python
data = {
    "Rahul": 90,
    "Aman": 90,
    "Karan": 80
}
```

The two tied players produce:

```python
(-90, "Rahul")
(-90, "Aman")
```

The first tuple elements are equal, so Python compares the names. `"Aman"` sorts before `"Rahul"`.

## Edge Cases

- Empty dictionary: any valid positive `n` returns `None`.
- `n = 0` or negative `n`: returns `None`.
- `n` greater than the number of players: returns `None`.
- Tied scores: alphabetical player name breaks the tie.
- Negative scores: still rank correctly because negating the score reverses the numeric order.

## Complexity

Let **m** be the number of players.

- **Time Complexity:** `O(m log m)` for sorting.
- **Space Complexity:** `O(m)` for the sorted list.

## Revision Takeaway

- `dict.items()` gives `(key, value)` pairs.
- A lambda can return a tuple: `(first_sort_rule, second_sort_rule)`.
- Python compares tuples from left to right.
- `(-score, name)` means score descending, then name ascending.
- Convert a 1-based position to a Python index with `n - 1`.
- Use `[0]` to extract the name from a `(name, score)` pair.
