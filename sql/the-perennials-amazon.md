# The Perennials — Amazon

## Question

A clickstream database captures user activity in a consumer app, including logins, searches, purchases and crashes. For a long-term trend report, find the event types that were recorded in at least 12 different calendar months, where the same month in different years counts separately.

### Table: `event_data`

| Column | Type |
|---|---|
| event_id | INTEGER |
| event_type | TEXT |
| user_id | INTEGER |
| event_timestamp | TIMESTAMP |
| payload | TEXT |
| tags | TEXT |
| properties | TEXT |

## SQL solution

```sql
SELECT
    event_type
FROM event_data
GROUP BY event_type
HAVING COUNT(
    DISTINCT DATE_TRUNC('month', event_timestamp)
) >= 12;
```

## Explanation

1. `GROUP BY event_type` creates one group for each event type.
2. `DATE_TRUNC('month', event_timestamp)` converts each timestamp to the first day of its calendar month. The year is preserved, so January 2024 and January 2025 are different months.
3. `COUNT(DISTINCT ...)` counts each unique calendar month once, even if that event type occurred many times during the month.
4. `HAVING ... >= 12` keeps only event types recorded in at least 12 different calendar months.

## Key concept

- `COUNT(event_id)` counts event records.
- `COUNT(DISTINCT DATE_TRUNC('month', event_timestamp))` counts unique calendar months.
- `HAVING` filters groups after aggregation.
