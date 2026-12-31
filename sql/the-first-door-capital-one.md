# The First Door — Capital One

## Question

The growth team is redesigning onboarding around how people enter the mobile app, using the event log in `app_event_deliveries`. Return the user recorded on the latest delivery of each event.

### Table: `app_event_deliveries`

| Column | Type |
|---|---|
| delivery_id | INTEGER |
| event_uuid | TEXT |
| user_id | INTEGER |
| event_name | TEXT |
| event_ts | TIMESTAMP |
| received_ts | TIMESTAMP |

## Solution

```sql
SELECT
    event_uuid,
    user_id
FROM (
    SELECT
        event_uuid,
        user_id,
        ROW_NUMBER() OVER (
            PARTITION BY event_uuid
            ORDER BY received_ts DESC
        ) AS rn
    FROM app_event_deliveries
) AS ranked_deliveries
WHERE rn = 1;
```

## Explanation

1. `PARTITION BY event_uuid` creates a separate group for each event.
2. `ORDER BY received_ts DESC` places the latest delivery first within each event group.
3. `ROW_NUMBER()` assigns 1 to the latest delivery in every group.
4. `WHERE rn = 1` keeps only that delivery's `event_uuid` and `user_id`.

## Key takeaway

Use `ROW_NUMBER() OVER (PARTITION BY group_column ORDER BY timestamp_column DESC)` when you need the latest row from each group.

`LAG()` and `LEAD()` are not needed for this problem.
