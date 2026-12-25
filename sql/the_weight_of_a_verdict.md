# The Weight of a Verdict

## Question

Each pipeline run in `data_pipes` gets benchmarked by the data platform team against every run sharing its status, using the total rows ingested across that status (a status whose runs never recorded an ingest count has no benchmark). Return every run with its original columns intact, alongside that status-wide total.

## Table schema

Table: `data_pipes`

| Column | Type |
|---|---|
| pipe_id | INTEGER |
| pipe_name | TEXT |
| status | TEXT |
| rows_in | INTEGER |
| rows_out | INTEGER |
| start_at | TIMESTAMP |
| dur_secs | INTEGER |

## Correct SQL

```sql
SELECT
    *,
    SUM(rows_in) OVER (PARTITION BY status) AS status_total_rows_in
FROM data_pipes
ORDER BY status_total_rows_in DESC;
```

## Explanation

### 1. Understand the requirement

We need to calculate the total `rows_in` separately for each `status`.

For example:

| pipe_id | status | rows_in |
|---:|---|---:|
| 1 | SUCCESS | 100 |
| 2 | FAILED | 50 |
| 3 | SUCCESS | 200 |
| 4 | FAILED | 30 |
| 5 | SUCCESS | 150 |

The status-wise totals are:

- SUCCESS = 100 + 200 + 150 = 450
- FAILED = 50 + 30 = 80

### 2. Why use PARTITION BY?

`PARTITION BY status` separates rows into groups based on their status for the window calculation.

`SUM(rows_in)` adds the `rows_in` values inside each status group.

So the result looks like this:

| pipe_id | status | rows_in | status_total_rows_in |
|---:|---|---:|---:|
| 1 | SUCCESS | 100 | 450 |
| 2 | FAILED | 50 | 80 |
| 3 | SUCCESS | 200 | 450 |
| 4 | FAILED | 30 | 80 |
| 5 | SUCCESS | 150 | 450 |

### 3. Why not GROUP BY?

A normal `GROUP BY status` returns one row per status. But the question asks us to keep every pipeline run and all its original columns.

A window function calculates the status total while preserving every original row.

### 4. What if rows_in is NULL?

`SUM()` ignores NULL values. If every `rows_in` value for a status is NULL, the sum is NULL. The original rows are still returned, so that status has no benchmark as required.

## Key takeaway

- `GROUP BY status` → combines rows into one result per status.
- `SUM(rows_in) OVER (PARTITION BY status)` → calculates one total per status and repeats it on every original row.
