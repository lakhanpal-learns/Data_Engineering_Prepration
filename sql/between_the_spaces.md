# Between the Spaces

## Problem

Return each message's ID and its word count from the `chat_msgs` table. Treat every space in the content as a divider between words.

## SQL Solution

```sql
SELECT
    message_id,
    LENGTH(content) - LENGTH(REPLACE(content, ' ', '')) + 1 AS word_count
FROM chat_msgs;
```

## Explanation

The key observation is:

**Word count = Number of spaces + 1**

For example, `I love SQL` contains 2 spaces, so it has 3 words.

1. `LENGTH(content)` counts all characters, including spaces.
2. `REPLACE(content, ' ', '')` removes every space.
3. `LENGTH(REPLACE(content, ' ', ''))` counts the characters after removing spaces.
4. Subtracting the second length from the original length gives the number of spaces.
5. Add 1 to get the word count.

## Dry Run

For `content = 'I love SQL'`:

| Expression | Result |
|---|---:|
| `LENGTH(content)` | 10 |
| `REPLACE(content, ' ', '')` | `IloveSQL` |
| `LENGTH(REPLACE(content, ' ', ''))` | 8 |
| Number of spaces: `10 - 8` | 2 |
| Word count: `2 + 1` | **3** |

## Important Note

This follows the problem's literal rule: every space is a divider. Consecutive spaces are each counted, so this is not the same as counting words in ordinary natural language. The query assumes non-empty content and uses `message_id` as the ID column name.
