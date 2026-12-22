# Content Sorted by Duration — Allstate

## Original problem

Nobody can tell from our content report how far each piece in `content_items` runs short of the longest one in the whole catalog. Return every item with all of its columns, its duration, and that shortfall, both figures in seconds as decimals.

## Table: `content_items`

| Column | Type |
|---|---|
| content_id | INTEGER |
| title | TEXT |
| content_type | TEXT |
| duration_seconds | INTEGER |
| creator_id | INTEGER |
| publish_date | DATE |

Rows: 3,000,000

## 1. English breakdown

- **"Nobody can tell from our content report"**: the current report is missing a useful piece of information.
- **"How far each piece ... runs short of the longest one"**: calculate how many seconds shorter each item is than the longest item.
- **"In the whole catalog"**: compare every row against one maximum across the entire table, not a separate maximum per content type, creator, or date.
- **"Return every item"**: include every row; do not filter records.
- **"With all of its columns"**: keep all six original columns.
- **"Its duration"**: add a decimal version of `duration_seconds`, named `duration_decimal`.
- **"And that shortfall"**: add the difference between the overall maximum and the current row's duration, named `diff_from_longest`.
- **"Both figures in seconds as decimals"**: both calculated columns should use a DECIMAL data type and represent seconds.

## 2. Final SQL solution

```sql
SELECT
    *,
    CAST(duration_seconds AS DECIMAL) AS duration_decimal,
    CAST(
        MAX(duration_seconds) OVER () - duration_seconds
        AS DECIMAL
    ) AS diff_from_longest
FROM content_items;
```

## 3. Explanation, line by line

### Keep every original column

```sql
SELECT *
FROM content_items;
```

The asterisk (`*`) selects all original columns from the table.

### Convert the duration to DECIMAL

```sql
CAST(duration_seconds AS DECIMAL) AS duration_decimal
```

- `CAST(value AS DECIMAL)` converts a value to the DECIMAL data type.
- `AS duration_decimal` gives the calculated output column its requested name.

### Find the longest duration across the whole table

```sql
MAX(duration_seconds) OVER ()
```

- `MAX(duration_seconds)` finds the largest non-NULL duration.
- `OVER ()` makes this a window function over the entire result set.
- It keeps the individual rows instead of collapsing them into one aggregate row.
- The same overall maximum is available alongside every row.

### Calculate how far each item falls short

```sql
MAX(duration_seconds) OVER () - duration_seconds
```

Subtract the current row's duration from the maximum duration across the whole table.

The complete expression is cast to DECIMAL and named `diff_from_longest`.

## 4. Dry run

This is an illustrative example, not the actual challenge dataset. Assume the longest duration is 1,000 seconds.

| content_id | content_type | duration_seconds |
|---:|---|---:|
| 1 | article | 100 |
| 2 | podcast | 300 |
| 3 | video | 1,000 |
| 4 | short | 200 |

After `MAX(duration_seconds) OVER ()`:

| content_id | duration_seconds | maximum_duration |
|---:|---:|---:|
| 1 | 100 | 1,000 |
| 2 | 300 | 1,000 |
| 3 | 1,000 | 1,000 |
| 4 | 200 | 1,000 |

After subtraction and conversion:

| content_id | duration_decimal | diff_from_longest |
|---:|---:|---:|
| 1 | 100.0 | 900.0 |
| 2 | 300.0 | 700.0 |
| 3 | 1,000.0 | 0.0 |
| 4 | 200.0 | 800.0 |

The longest item has a shortfall of zero because it is not shorter than itself.

## 5. NULL handling

The supplied target preview includes a row where `duration_seconds` is NULL.

- `MAX(duration_seconds)` ignores NULL values when finding the maximum.
- Casting NULL to DECIMAL still produces NULL.
- Subtracting NULL from the maximum produces NULL.

Therefore, both calculated columns are NULL for that row. Do not replace NULL with zero: an unknown duration is not the same as a zero-second duration.

## 6. Common mistakes

- **Grouping by content type:** incorrect because the prompt asks for the longest duration across the whole catalog.
- **Using plain aggregate `MAX(duration_seconds)`:** this returns one aggregate value and does not preserve all original rows in the same way.
- **Filtering with `WHERE`:** incorrect because every item must be returned.
- **Reversing the subtraction:** use maximum minus current duration, not current duration minus maximum.
- **Adding an unnecessary sort:** the prompt does not request an order, so no `ORDER BY` is required.

## 7. Key concepts

| SQL expression | Meaning |
|---|---|
| `SELECT *` | Return all original columns |
| `CAST(value AS DECIMAL)` | Convert a value to DECIMAL |
| `MAX(column)` | Find the largest non-NULL value |
| `OVER ()` | Apply a window calculation across the whole result set while retaining rows |
| `AS alias` | Name an output column |

## 8. Target-preview observation

The supplied preview displays values such as `154` and `4606` without a visible decimal suffix, even though the written prompt requests DECIMAL values. Numeric display formatting varies by SQL engine and client. The query follows the written requirement by explicitly casting both calculated expressions to DECIMAL.

## 9. Performance note

The table contains 3 million rows. The database must determine the maximum duration and return every row. The exact execution plan and cost depend on the SQL engine, storage, and optimizations. A window function expresses the whole-table maximum directly and avoids a self-join.

## Final takeaway

The key pattern is:

```sql
MAX(column_name) OVER () - current_row_column
```

Use this when each row must be compared with one overall value calculated across the full table.
