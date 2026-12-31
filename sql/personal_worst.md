# Personal Worst

**Company:** ESPN

## Question

For a mid-year stability review, the reliability engineering function is looking at error records first seen from January through June. Find the largest occurrence count on any one of those records for each service, sorted from the highest count to the lowest.

### Table: `err_tracks`

| Column | Data type |
|---|---|
| `err_id` | INTEGER |
| `err_type` | TEXT |
| `message` | TEXT |
| `svc_name` | TEXT |
| `severity` | TEXT |
| `count` | INTEGER |
| `first_at` | TIMESTAMP |

## SQL Solution

```sql
SELECT
    svc_name,
    MAX(count) AS highest_count
FROM err_tracks
WHERE first_at >= '2026-01-01'
  AND first_at < '2026-07-01'
GROUP BY svc_name
ORDER BY highest_count DESC;
```

## Explanation

1. **WHERE** filters records first seen from January 1 through June 30, 2026.
2. **GROUP BY svc_name** groups the remaining records by service.
3. **MAX(count)** finds the largest occurrence-count value within each service.
4. **ORDER BY highest_count DESC** sorts services from the largest value to the smallest.

**Why `MAX(count)` instead of `COUNT(*)`?** The question asks for the largest value in the `count` column on a single record, not the number of records. `COUNT(*)` would count rows in each service group.
