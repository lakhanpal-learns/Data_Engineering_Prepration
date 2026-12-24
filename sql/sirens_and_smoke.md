# Sirens and Smoke

## Problem

Which alerts in `alert_events` fired during 2026 at high or critical severity, regardless of the casing of the severity text? Return each matching alert's full row.

## SQL Solution

```sql
SELECT *
FROM alert_events
WHERE fired_at >= '2026-01-01'
  AND fired_at < '2027-01-01'
  AND LOWER(severity) IN ('high', 'critical');
```

## Explanation

1. `SELECT *` returns every column for each matching alert.
2. `fired_at >= '2026-01-01'` includes alerts from the start of 2026.
3. `fired_at < '2027-01-01'` excludes alerts from 2027 onward. Together, these conditions cover the full year 2026.
4. `LOWER(severity)` converts severity text to lowercase, so values such as `HIGH`, `High`, and `CrItIcAl` can match.
5. `IN ('high', 'critical')` keeps only high- or critical-severity alerts.

## Why the Original Query Needed Changes

- `fired_at = '20260101'` checks one date, not the entire year.
- Comparing severity directly does not reliably handle mixed casing.
- `AND` has higher precedence than `OR`, so ungrouped conditions can include rows that do not meet the date condition.
- Single quotes are used for string values in standard SQL.

## Note

The date range assumes `fired_at` is a date or timestamp column. The half-open range also handles timestamps throughout December 31 without needing an end-of-day time.
