# The Ranked Dict

## Problem

Given a dictionary `scores` mapping player names to points, build a leaderboard ordered from highest score to lowest score. Scores may be negative or fractional. An empty dictionary should return an empty list.

### Example

Input:

```python
scores = {"bob": 87, "dave": 70, "alice": 95, "carol": 95}
```

Output:

```python
[["alice", 95], ["carol", 95], ["bob", 87], ["dave", 70]]
```

## Solution

```python
def rank_players(scores):
    sorted_scores = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    result = [[name, score] for name, score in sorted_scores]

    return result
```

## Explanation

1. `scores.items()` returns the dictionary's key-value pairs. Each pair contains a player name and their score.
2. `sorted(..., key=lambda item: item[1], reverse=True)` sorts those pairs by the score (the second element), from highest to lowest.
3. `[[name, score] for name, score in sorted_scores]` converts each tuple into a two-element list. The list comprehension collects those individual lists into one outer list.
4. `return result` returns the leaderboard.

Python's sort is stable, so players with equal scores retain their original insertion order in the input dictionary.

## Dry Run

Input:

```python
scores = {"bob": 87, "dave": 70, "alice": 95, "carol": 95}
```

After `scores.items()`:

```python
[("bob", 87), ("dave", 70), ("alice", 95), ("carol", 95)]
```

After sorting by `item[1]` in descending order:

```python
[("alice", 95), ("carol", 95), ("bob", 87), ("dave", 70)]
```

After the list comprehension:

```python
[["alice", 95], ["carol", 95], ["bob", 87], ["dave", 70]]
```

## Edge Cases

- Empty dictionary: `rank_players({})` returns `[]`.
- Negative scores: sorted correctly from highest to lowest.
- Fractional scores: sorted correctly because Python compares numeric values.
- Tied scores: retain their original insertion order.

## Complexity

Let **n** be the number of players.

- **Time Complexity:** `O(n log n)` for sorting, plus `O(n)` to build the result. Overall: `O(n log n)`.
- **Space Complexity:** `O(n)` for the sorted pairs and resulting leaderboard.

## Revision Takeaway

- `dict.items()`: gets key-value pairs.
- `item[0]`: key (player name); `item[1]`: value (score).
- `key=lambda item: item[1]`: tells `sorted()` to compare scores.
- `reverse=True`: sorts in descending order.
- List comprehension converts each tuple into a list and gathers them into one list.
