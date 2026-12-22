# Transaction Source Features

**Topic:** Filtering, NULL checks, DISTINCT, sorting

## Problem

Each feature in `ml_features` is logged on several rows, and some of the rows whose source is `user_sessions` were saved with no average value. Return the names of those features, each listed once, in alphabetical order.

## 1. Understand the requirement

- The same feature can appear in multiple rows.
- Keep only rows where `source` is exactly `user_sessions`.
- From those rows, keep records where `avg_val` is missing (`NULL`).
- Return only `feat_name`.
- List each feature name once.
- Sort names alphabetically from A to Z.

## 2. SQL solution

```sql
SELECT DISTINCT
    feat_name
FROM ml_features
WHERE source = 'user_sessions'
  AND avg_val IS NULL
ORDER BY feat_name ASC;
```

## 3. Line-by-line explanation

### Select one column and remove duplicate names

```sql
SELECT DISTINCT feat_name
```

- `SELECT` specifies the output column.
- `DISTINCT` returns each distinct feature name once, even if several qualifying rows have that same name.

### Choose the source table

```sql
FROM ml_features
```

The records are read from `ml_features`.

### Filter the source

```sql
WHERE source = 'user_sessions'
```

Only rows whose `source` value equals the text `user_sessions` qualify.

### Filter missing averages

```sql
AND avg_val IS NULL
```

The row must also have a missing average value. `AND` requires both conditions to be true.

Use `IS NULL`, not `= NULL`. Comparisons such as `avg_val = NULL` evaluate to UNKNOWN under SQL's NULL logic, rather than identifying missing values.

### Sort alphabetically

```sql
ORDER BY feat_name ASC;
```

- `ORDER BY` sorts the output.
- `ASC` means ascending order (A to Z).

## 4. Dry run

Example rows:

| feat_name | avg_val | source |
|---|---:|---|
| cart_value | NULL | user_sessions |
| click_rate | NULL | user_sessions |
| cart_value | NULL | user_sessions |
| avg_order | NULL | user_sessions |
| scroll_pct | 0.6 | user_sessions |
| click_rate | NULL | transactions |

Apply both WHERE conditions:

- Keep the first four rows.
- Exclude `scroll_pct` because `avg_val` is not NULL.
- Exclude the last `click_rate` row because its source is not `user_sessions`.

Then `DISTINCT` removes repeated feature names, and `ORDER BY` sorts the remaining names.

Expected output:

| feat_name |
|---|
| avg_order |
| cart_value |
| click_rate |

## 5. Important concepts

| SQL concept | Purpose |
|---|---|
| `WHERE` | Filters rows |
| `=` | Checks equality for ordinary values |
| `AND` | Requires both conditions to be true |
| `IS NULL` | Checks whether a value is missing |
| `DISTINCT` | Removes duplicate result rows |
| `ORDER BY` | Sorts the result |
| `ASC` | Ascending order |

## 6. Common mistakes

- Writing `avg_val = NULL` instead of `avg_val IS NULL`.
- Forgetting the source condition, which would include missing averages from other sources.
- Forgetting `DISTINCT`, which could return the same feature name multiple times.
- Sorting before understanding that the requested order is alphabetical; `ASC` makes it explicit.
- Using `DISTINCT` on extra columns: the requirement is unique feature names, so select only `feat_name`.

## 7. Execution logic

Conceptually, SQL:
1. Reads rows from `ml_features`.
2. Filters for `source = 'user_sessions'` and `avg_val IS NULL`.
3. Produces unique `feat_name` values.
4. Sorts those names alphabetically.

The query is read-only and does not change the source table.
