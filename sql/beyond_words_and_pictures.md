# Beyond Words and Pictures

## Question

Every message in a workplace chat app is logged with a type and, in `reply_to`, the ID of the user the message was addressed to. The only built-in types are the 2 stored exactly as `text` and `image`, and product analytics treats every other distinct stored value as its own custom type.

Count the messages each recipient received of each custom type, leaving out messages with no recipient.

## Table: `chat_msgs`

| Column | Type |
|---|---|
| msg_id | INTEGER |
| channel | TEXT |
| sender_id | INTEGER |
| content | TEXT |
| msg_type | TEXT |
| sent_at | TIMESTAMP |
| edited | BOOLEAN |
| reply_to | INTEGER |

## SQL Solution

```sql
SELECT
    reply_to AS recipient_id,
    msg_type,
    COUNT(*) AS msg_count
FROM chat_msgs
WHERE reply_to IS NOT NULL
  AND msg_type NOT IN ('text', 'image')
GROUP BY reply_to, msg_type
ORDER BY reply_to, msg_type;
```

## Explanation

### 1. Understand the columns

- `reply_to` stores the ID of the user who received the message. We rename it as `recipient_id` in the output.
- `msg_type` stores the message type, such as `file`, `reaction`, or `text`.

### 2. Remove messages without a recipient

```sql
WHERE reply_to IS NOT NULL
```

A message with `reply_to = NULL` has no recorded recipient, so we leave it out.

### 3. Keep only custom message types

```sql
AND msg_type NOT IN ('text', 'image')
```

The question says the built-in values are stored **exactly** as lowercase `text` and `image`.

That means:
- `text` → exclude
- `image` → exclude
- `Text` → include (custom type)
- `Image` → include (custom type)
- `file`, `FILE`, `reaction` → include

Do not use `LOWER(msg_type)`: that would turn `Text` into `text` and incorrectly exclude it.

### 4. Group by recipient and message type

```sql
GROUP BY reply_to, msg_type
```

This creates one group for each unique combination of recipient and message type.

For example, all `file` messages received by user 5 go into one group, while `reaction` messages received by user 5 go into another group.

### 5. Count messages in each group

```sql
COUNT(*) AS msg_count
```

Counts the number of rows/messages in each recipient-and-type group.

### 6. Sort the output

```sql
ORDER BY reply_to, msg_type
```

Sorts the result by recipient ID, then message type. This is for readable output.

## Remember the logic

1. Ignore messages with no recipient.
2. Exclude only the exact lowercase values `text` and `image`.
3. Group by recipient and message type.
4. Count messages in each group.

**Key lesson:** Case matters here. `text` and `Text` are different stored values, so only the exact lowercase built-in values are excluded.
